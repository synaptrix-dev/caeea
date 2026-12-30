"""Merge structured engineering records into a lightweight project-state mapping."""


def update_project_state(state: dict, records: dict) -> dict:
    if not isinstance(state, dict) or not isinstance(records, dict):
        raise ValueError("state and records must be mappings")

    updated = dict(state)
    updated.setdefault("known_defects", [])
    updated.setdefault("unresolved_issues", [])
    updated.setdefault("validated_requirements", [])
    updated.setdefault("validation_runs", [])

    defects = records.get("defects", [])
    if not isinstance(defects, list):
        raise ValueError("defects must be a list")
    for defect in defects:
        if defect not in updated["known_defects"]:
            updated["known_defects"].append(defect)

    issues = records.get("unresolved_issues", [])
    if not isinstance(issues, list):
        raise ValueError("unresolved_issues must be a list")
    for issue in issues:
        if issue not in updated["unresolved_issues"]:
            updated["unresolved_issues"].append(issue)

    validations = records.get("validations", [])
    if not isinstance(validations, list):
        raise ValueError("validations must be a list")
    for validation in validations:
        validation_id = validation.get("id") if isinstance(validation, dict) else None
        if not validation_id:
            raise ValueError("validation record requires id")
        if validation_id not in [item.get("id") for item in updated["validation_runs"]]:
            updated["validation_runs"].append(validation)
        if validation.get("status") == "passed":
            for requirement_id in validation.get("requirement_ids", []):
                if requirement_id not in updated["validated_requirements"]:
                    updated["validated_requirements"].append(requirement_id)

    return updated
