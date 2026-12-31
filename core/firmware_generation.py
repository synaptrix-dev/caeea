"""Request a constrained firmware candidate and verify it without applying it."""

from pathlib import Path

from .benchmarking import summarize_model_runs
from .context_selector import select_context_with_budget
from .generated_code_verifier import validate_candidate_files, verify_generated_firmware
from .model_provider import ProviderFailure
from .security_controls import validate_model_tool_request
from .task_classifier import classify_task


def generate_and_verify_firmware(task: str, model_orchestrator, repository_root: Path, max_context_chars=12000) -> dict:
    if not isinstance(task, str) or not task.strip():
        raise ValueError("task must be a non-empty string")
    if max_context_chars <= 0:
        raise ValueError("max_context_chars must be positive")

    generation_task = "Implement firmware candidate for ESP8266 reference project: " + task.strip()
    classification = classify_task(generation_task)
    selected = select_context_with_budget(classification, repository_root, max_context_chars)
    context = []
    for item in selected["selected"]:
        path = Path(repository_root) / item["path"]
        if path.is_file():
            context.append({**item, "content": path.read_text(encoding="utf-8")})

    try:
        response = model_orchestrator.execute(
            generation_task,
            context,
            "firmware_engineer",
            classification,
            metadata={
                "required_outputs": ["files", "citations", "uncertainties"],
                "inputs": {},
                "generation_constraints": {
                    "files": "A JSON object mapping only relative src/, include/, or test/ C/C++ paths to complete text contents.",
                    "no_other_fields": True,
                    "no_commands": True,
                    "no_file_writes": True,
                    "no_physical_validation_claims": True,
                },
            },
        )
    except ProviderFailure as error:
        return {
            "status": "provider_failed",
            "provider_error": {"code": error.code, "retryable": error.retryable},
            "candidate_verified": False,
            "engineering_acceptance": "not_accepted",
            "model_calls": 1,
            "correction_cycles": 0,
            "benchmark": summarize_model_runs([{
                "response": {"provider": "openai", "status": "failed", "usage": {}},
                "engineering_acceptance": "not_accepted",
            }]),
        }

    content = response.get("content", {}) if isinstance(response, dict) else {}
    files = content.get("files") if isinstance(content, dict) else None
    candidate_errors = validate_candidate_files(files)
    candidate_errors.extend(validate_model_tool_request(content))
    citations = content.get("citations") if isinstance(content, dict) else None
    allowed_paths = {item.get("path") for item in context}
    if not isinstance(citations, list) or not citations:
        candidate_errors.append("generated candidate must cite submitted engineering context")
    elif any(not isinstance(path, str) or path not in allowed_paths for path in citations):
        candidate_errors.append("generated candidate cites context that was not submitted")
    uncertainties = content.get("uncertainties") if isinstance(content, dict) else None
    if not isinstance(uncertainties, list) or any(not isinstance(item, str) for item in uncertainties):
        candidate_errors.append("generated candidate must include uncertainty notes")
    if isinstance(content, dict) and any(
        content.get(key) is True for key in ("physical_claim", "physical_validation_performed")
    ):
        candidate_errors.append("generated candidate cannot claim physical validation")
    if candidate_errors:
        verification = {
            "status": "rejected",
            "accepted": False,
            "errors": candidate_errors,
            "staging_only": True,
            "original_project_modified": False,
        }
    else:
        verification = verify_generated_firmware(files, repository_root)

    run = {
        "response": response,
        "engineering_acceptance": verification.get("engineering_acceptance", "not_accepted"),
        "correction_cycles": 0,
    }
    return {
        "status": "candidate_verified" if verification.get("status") == "passed" else verification.get("status", "inconclusive"),
        "provider": response.get("provider"),
        "model": response.get("model"),
        "usage": response.get("usage", {}),
        "execution_time_seconds": response.get("execution_time_seconds"),
        "candidate_verified": verification.get("status") == "passed",
        "engineering_acceptance": verification.get("engineering_acceptance", "not_accepted"),
        "model_calls": 1,
        "correction_cycles": 0,
        "candidate_file_paths": sorted(files) if isinstance(files, dict) else [],
        "context_budget": {
            "estimated_chars": selected["budget"]["estimated_chars"],
            "max_chars": selected["budget"]["max_chars"],
            "deferred": selected["deferred"],
        },
        "verification": verification,
        "benchmark": summarize_model_runs([run]),
    }
