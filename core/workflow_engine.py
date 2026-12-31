"""Provider-independent workflow orchestration for the Milestone 03 runtime."""

import json
import uuid
from pathlib import Path

from .context_selector import select_context
from .project_state import update_project_state
from .task_classifier import classify_task
from .validation_processor import process_validation


DEFAULT_STATE = {
    "id": "STATE-CAEEA-001",
    "status": "active",
    "known_defects": [],
    "unresolved_issues": [],
    "validated_requirements": [],
    "validation_runs": [],
}


def load_json(path: Path) -> dict:
    with path.open("r", encoding="utf-8") as handle:
        value = json.load(handle)
    if not isinstance(value, dict):
        raise ValueError(f"top-level JSON must be an object: {path}")
    return value


def load_validations(path: Path) -> list:
    with path.open("r", encoding="utf-8") as handle:
        value = json.load(handle)

    if isinstance(value, dict) and isinstance(value.get("validations"), list):
        value = value["validations"]
    elif isinstance(value, dict) and str(value.get("id", "")).startswith("PHY-"):
        status_map = {
            "pending-human-confirmation": "not-run",
            "passed": "passed",
            "failed": "failed",
            "inconclusive": "inconclusive",
        }
        status = status_map.get(value.get("status"), "inconclusive")
        human_confirmed = value.get("human_confirmed") is True
        physical_claim = status == "passed" and human_confirmed
        value = [{
            "id": value["id"],
            "type": "physical_validation",
            "status": status,
            "verification_level": "V3",
            "physical_claim": physical_claim,
            "artifact": value.get("supporting_evidence", []),
            "notes": value.get("actual_result") or "Human-controlled physical intake; confirmation not completed.",
        }]

    if not isinstance(value, list):
        raise ValueError("validation input must be a list, validation wrapper or physical intake record")
    return value


def execute_workflow(
    task_text: str,
    repository_root: Path,
    workflow_path: Path = None,
    validation_path: Path = None,
    state_path: Path = None,
    model_orchestrator=None,
    specialist: str = "system_architect",
    specialist_coordinator=None,
) -> dict:
    """Execute the deterministic core and return a traceable report."""
    if not isinstance(task_text, str) or not task_text.strip():
        raise ValueError("task text must be a non-empty string")

    classification = classify_task(task_text)
    context = select_context(classification, repository_root)

    workflow = None
    if workflow_path:
        workflow = load_json(workflow_path)
        workflow_text = workflow.get("task", "")
        if workflow_text:
            classification = classify_task(workflow_text)
            context = select_context(classification, repository_root)

    model_response = None
    specialist_orchestration = None
    if model_orchestrator:
        model_context = [item["path"] for item in context["selected"]]
        model_response = model_orchestrator.execute(task_text, model_context, specialist, classification)
    if specialist_coordinator:
        model_context = []
        for item in context["selected"]:
            path = repository_root / item["path"]
            if path.is_file():
                model_context.append({**item, "content": path.read_text(encoding="utf-8")})
        specialist_orchestration = specialist_coordinator.run(task_text, classification, model_context)

    normalized_validations = []
    if validation_path:
        for record in load_validations(validation_path):
            normalized_validations.append(process_validation(record))

    state = dict(DEFAULT_STATE)
    if state_path:
        state = load_json(state_path)

    state_updates = {
        "defects": workflow.get("known_defects", []) if workflow else [],
        "unresolved_issues": workflow.get("unresolved_issues", []) if workflow else context["missing"],
        "validations": normalized_validations,
        "specialist_run": specialist_orchestration,
    }
    if context["missing"]:
        for issue in context["missing"]:
            if issue not in state_updates["unresolved_issues"]:
                state_updates["unresolved_issues"].append(issue)

    updated_state = update_project_state(state, state_updates)

    passed = [item for item in normalized_validations if item["status"] == "passed"]
    failed = [item for item in normalized_validations if item["status"] == "failed"]
    not_run = [item for item in normalized_validations if item["status"] == "not-run"]

    physical_validation = any(
        item.get("physical_claim") and item["verification_level"] == "V3"
        for item in normalized_validations
    )

    required_validation = set(classification["validation_requirements"])
    report_status = "inconclusive"
    if failed:
        report_status = "failed"
    elif normalized_validations and not_run:
        report_status = "blocked"
    elif not normalized_validations:
        report_status = "planned"
    else:
        report_status = "passed" if passed and not failed else "inconclusive"

    acceptance_status = "blocked" if not_run or failed or context["missing"] or report_status in ("failed", "inconclusive") else "unverified"
    if report_status == "passed" and not physical_validation:
        acceptance_status = "partially_verified"
    if report_status == "passed" and physical_validation:
        acceptance_status = "verified"

    requirements = workflow.get("requirement_ids", []) if workflow else []
    decisions = workflow.get("decision_ids", []) if workflow else []
    evidence = workflow.get("evidence_ids", []) if workflow else []

    report = {
        "schema_version": "1.0",
        "report_id": "RPT-" + uuid.uuid4().hex[:12].upper(),
        "task": workflow.get("task", task_text) if workflow else task_text,
        "workflow_id": workflow.get("id") if workflow else None,
        "classification": classification,
        "context": context,
        "required_validation": sorted(required_validation),
        "validations": normalized_validations,
        "project_state": updated_state,
        "traceability": {
            "requirement_ids": requirements,
            "decision_ids": decisions,
            "evidence_ids": evidence,
            "context_paths": [item["path"] for item in context["selected"]],
        },
        "physical_validation_performed": physical_validation,
        "status": report_status,
        "acceptance_status": acceptance_status,
        "model_integration": "provider-neutral-foundation" if model_response or specialist_orchestration else "out_of_scope",
        "model_response": model_response,
        "specialist_orchestration": specialist_orchestration,
    }

    if workflow:
        report["engineering_steps"] = workflow.get("engineering_steps", [])
        report["acceptance_criteria"] = workflow.get("acceptance_criteria", [])

    return report


def write_report(report: dict, output_path: Path) -> Path:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("w", encoding="utf-8") as handle:
        json.dump(report, handle, indent=2)
        handle.write("\n")
    return output_path
