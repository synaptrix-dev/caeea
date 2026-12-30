"""Basic structural validation for generated CAEEA task reports."""


def validate_task_report(report: dict) -> list:
    if not isinstance(report, dict):
        return ["report must be an object"]

    required = (
        "schema_version", "report_id", "task", "classification", "context",
        "required_validation", "validations", "project_state", "traceability",
        "physical_validation_performed", "status", "acceptance_status",
        "model_integration",
    )
    errors = [f"missing required field: {field}" for field in required if field not in report]

    if report.get("model_integration") not in {"out_of_scope", "provider-neutral-foundation"}:
        errors.append("model_integration must be out_of_scope or provider-neutral-foundation")

    if report.get("physical_validation_performed") is not False:
        for validation in report.get("validations", []):
            if validation.get("physical_claim") and validation.get("verification_level") != "V3":
                errors.append("physical claim must use verification_level V3")

    if not isinstance(report.get("validations"), list):
        errors.append("validations must be a list")

    physical_claimed = any(
        item.get("physical_claim") is True and item.get("verification_level") == "V3"
        for item in report.get("validations", [])
        if isinstance(item, dict)
    )
    if report.get("physical_validation_performed") and not physical_claimed:
        errors.append("physical_validation_performed requires a V3 physical_claim")

    return errors
