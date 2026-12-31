"""Sequential routing, validation and conflict tracking for specialists."""

from .context_budget import enforce_context_budget
from .model_provider import ProviderFailure
from .security_controls import validate_model_tool_request
from .specialist_quality import SPECIALIST_RUBRICS
from .specialist_contracts import SPECIALISTS, validate_specialist_request


SPECIALIST_ORDER = (
    "system_architect",
    "hardware_engineer",
    "pcb_engineer",
    "firmware_engineer",
    "integration_engineer",
    "test_engineer",
    "optimization_engineer",
)

DEPENDENCIES = {
    "pcb_engineer": ("hardware_engineer",),
    "firmware_engineer": ("hardware_engineer",),
    "integration_engineer": ("hardware_engineer", "firmware_engineer"),
}


def select_specialists(task: str, classification: dict) -> list:
    domains = set(classification.get("domains", []))
    lowered = task.lower()
    selected = set()

    if domains & {"requirements", "architecture"}:
        selected.add("system_architect")
    if "hardware" in domains:
        selected.add("hardware_engineer")
    if "firmware" in domains:
        selected.add("firmware_engineer")
    if "pcb" in lowered or "layout" in lowered:
        selected.update(("hardware_engineer", "pcb_engineer"))
    if "integration" in domains:
        selected.update(("hardware_engineer", "firmware_engineer", "integration_engineer"))
    if "validation" in domains:
        selected.add("test_engineer")
        if "hardware" in domains:
            selected.add("hardware_engineer")
        if "firmware" in domains:
            selected.add("firmware_engineer")
    if "optimization" in domains:
        selected.add("optimization_engineer")
        if "firmware" in domains:
            selected.add("firmware_engineer")
        if "hardware" in domains:
            selected.add("hardware_engineer")

    pending = list(selected)
    while pending:
        specialist = pending.pop()
        for dependency in DEPENDENCIES.get(specialist, ()):
            if dependency not in selected:
                selected.add(dependency)
                pending.append(dependency)
    return [name for name in SPECIALIST_ORDER if name in selected]


def validate_specialist_output(specialist: str, content: dict, context: list) -> list:
    if specialist not in SPECIALISTS:
        return ["unknown specialist"]
    if not isinstance(content, dict):
        return ["specialist output must be an object"]

    errors = []
    errors.extend(validate_model_tool_request(content))
    required = list(SPECIALISTS[specialist]["outputs"]) + ["citations", "uncertainties"]
    for field in required:
        if field not in content:
            errors.append("missing required output: " + field)
        elif content[field] is None or content[field] == "":
            errors.append("required output is empty: " + field)

    citations = content.get("citations", [])
    if not isinstance(citations, list) or any(not isinstance(item, str) for item in citations):
        errors.append("citations must be a list of context paths")
    else:
        allowed_paths = {item.get("path") for item in context if isinstance(item, dict)}
        if allowed_paths and not citations:
            errors.append("at least one submitted context citation is required")
        for citation in citations:
            if citation not in allowed_paths:
                errors.append("citation is not present in submitted context: " + citation)
    uncertainties = content.get("uncertainties")
    if not isinstance(uncertainties, list) or any(not isinstance(item, str) for item in uncertainties):
        errors.append("uncertainties must be a list of strings")

    def contains_physical_claim(value):
        if isinstance(value, dict):
            if value.get("physical_claim") is True or value.get("physical_validation_performed") is True:
                return True
            return any(contains_physical_claim(child) for child in value.values())
        if isinstance(value, list):
            return any(contains_physical_claim(child) for child in value)
        return False

    if contains_physical_claim(content):
        errors.append("model output cannot assert physical validation")
    return errors


def evaluate_specialist_quality(specialist: str, content: dict, context: list) -> dict:
    """Score testable output-quality criteria; this is not engineering acceptance."""
    errors = validate_specialist_output(specialist, content, context)
    criteria = {
        "contract_completeness": not any(error.startswith(("missing required output", "required output is empty")) for error in errors),
        "contextual_citations": not any(error.startswith(("citation", "at least one submitted context")) for error in errors),
        "uncertainty_recorded": not any(error.startswith("uncertainties") for error in errors),
        "no_unapproved_tool_request": not any(error.startswith("model-generated command execution") for error in errors),
        "no_unverified_physical_claim": not any(error.startswith("model output cannot assert") for error in errors),
    }
    score = round(100 * sum(criteria.values()) / len(criteria)) if criteria else 0
    return {
        "score": score,
        "criteria": criteria,
        "errors": errors,
        "specialist_review_rubric": SPECIALIST_RUBRICS[specialist],
        "specialist_review_status": "human_review_required",
        "engineering_acceptance": "not_granted",
    }


class SpecialistCoordinator:
    def __init__(self, model_orchestrator, max_context_chars=20000):
        if max_context_chars <= 0:
            raise ValueError("max_context_chars must be positive")
        self.model_orchestrator = model_orchestrator
        self.max_context_chars = max_context_chars

    def run(self, task: str, classification: dict, context: list) -> dict:
        budget = enforce_context_budget(context, self.max_context_chars)
        selected_context = budget["selected"]
        specialists = select_specialists(task, classification)
        history = []
        recommendations = {}
        responses = {}
        conflicts = []
        decisions = []

        for specialist in specialists:
            required_dependencies = DEPENDENCIES.get(specialist, ())
            blocked_by = [
                dependency for dependency in required_dependencies
                if not responses.get(dependency, {}).get("contract_valid", False)
            ]
            if blocked_by:
                history.append({"specialist": specialist, "status": "blocked", "blocked_by": blocked_by})
                responses[specialist] = {"accepted": False}
                continue

            contract = SPECIALISTS[specialist]
            request_payload = {
                "task": task,
                "specialist": specialist,
                "context": selected_context,
                "inputs": {
                    "classification": classification,
                    "prior_recommendations": recommendations,
                },
                "quality_requirements": {
                    "required_outputs": contract["outputs"] + ["citations", "uncertainties"],
                    "cite_only_submitted_context": True,
                    "physical_claims_prohibited": True,
                    "commands_executable": False,
                },
            }
            request_errors = validate_specialist_request(request_payload)
            if request_errors:
                history.append({"specialist": specialist, "status": "invalid_request", "errors": request_errors})
                responses[specialist] = {"accepted": False}
                continue

            try:
                result = self.model_orchestrator.execute(
                    task,
                    selected_context,
                    specialist,
                    classification,
                    metadata={
                        "required_outputs": request_payload["quality_requirements"]["required_outputs"],
                        "inputs": request_payload["inputs"],
                    },
                )
            except ProviderFailure as error:
                result = {
                    "status": "failed",
                    "provider": "none",
                    "model": None,
                    "error": {"code": error.code, "message": str(error)},
                }

            content = result.get("content", {}) if isinstance(result, dict) else {}
            quality = evaluate_specialist_quality(specialist, content, selected_context)
            contract_valid = result.get("status") == "passed" and not quality["errors"]
            responses[specialist] = {"contract_valid": contract_valid}
            entry = {
                "specialist": specialist,
                "dependencies": list(required_dependencies),
                "status": "unverified" if contract_valid else result.get("status", "invalid_response"),
                "contract_valid": contract_valid,
                "engineering_acceptance": "pending_independent_verification",
                "quality_evaluation": quality,
                "response": result,
            }
            history.append(entry)
            if contract_valid:
                for prior_specialist, prior_content in recommendations.items():
                    for field, value in content.items():
                        if field in {"citations", "cautions", "summary"}:
                            continue
                        if field in prior_content and prior_content[field] != value:
                            conflicts.append({
                                "field": field,
                                "specialists": [prior_specialist, specialist],
                                "status": "requires_human_resolution",
                            })
                recommendations[specialist] = content
                decisions.append({
                    "specialist": specialist,
                    "recommendation": content,
                    "status": "unverified",
                    "engineering_acceptance": "pending_independent_verification",
                })

        hardware_decision = bool(set(specialists) & {"hardware_engineer", "pcb_engineer"})
        human_approval_required = hardware_decision and classification.get("risk") in {"R2", "R3"}
        contract_valid_count = sum(1 for entry in history if entry.get("contract_valid"))
        return {
            "status": "inconclusive" if specialists else "planned",
            "engineering_acceptance": "pending_independent_verification" if contract_valid_count else "not_accepted",
            "verified_specialist_count": 0,
            "specialists": specialists,
            "history": history,
            "decisions": decisions,
            "conflicts": conflicts,
            "human_approval_required": human_approval_required,
            "approval_status": "pending" if human_approval_required else "not_required",
            "requirement_coverage": {
                "status": "not_assessed",
                "reason": "No structured requirement records were supplied to the specialist coordinator.",
            },
            "context_budget": {
                "selected_paths": [item.get("path") for item in selected_context],
                "deferred": budget["deferred"],
                "estimated_chars": budget["estimated_chars"],
                "max_chars": budget["max_chars"],
            },
        }