"""Standard-library validation for initial CAEEA JSON records."""

import json
from pathlib import Path

STATUS_VALUES = {
    "requirement": {"draft", "approved", "partially_verified", "verified", "blocked", "rejected"},
    "decision": {"proposed", "accepted", "superseded", "rejected"},
    "evidence": {"C1", "C2", "C3", "C4", "C5"},
    "validation": {"passed", "failed", "not-run", "inconclusive"},
    "project_state": {"active", "blocked", "complete", "archived"},
    "traceability": {"unverified", "partially_verified", "verified", "blocked"},
}


def load_json(path: Path) -> dict:
    with path.open("r", encoding="utf-8") as handle:
        value = json.load(handle)
    if not isinstance(value, dict):
        raise ValueError(f"top-level JSON must be an object: {path}")
    return value


def validate_record(record_type: str, record: dict) -> list:
    errors = []
    if record_type not in STATUS_VALUES:
        return [f"unknown record type: {record_type}"]
    if not isinstance(record, dict):
        return ["record must be an object"]

    required = {
        "requirement": ("id", "title", "status", "verification"),
        "decision": ("id", "title", "status", "rationale"),
        "evidence": ("id", "claim", "class", "source"),
        "validation": ("id", "type", "status", "verification_level"),
        "project_state": ("id", "status", "known_defects", "unresolved_issues"),
        "traceability": ("requirement_id", "implementation_refs", "test_refs", "evidence_ids", "validation_ids", "acceptance_status"),
    }[record_type]

    for field in required:
        if field not in record:
            errors.append(f"missing required field: {field}")

    status_field = "class" if record_type == "evidence" else "status"
    if status_field in record and record[status_field] not in STATUS_VALUES[record_type]:
        errors.append(f"invalid {status_field}: {record[status_field]}")

    if record_type == "evidence" and record.get("class") == "C1":
        if not record.get("actual_board"):
            errors.append("C1 evidence requires actual_board")

    if record_type == "validation":
        if record.get("verification_level") not in {"V0", "V1", "V2", "V3"}:
            errors.append("invalid verification_level")
        if record.get("physical_claim") and record.get("verification_level") != "V3":
            errors.append("physical_claim requires verification_level V3")

    if record_type == "traceability" and record.get("acceptance_status") not in STATUS_VALUES["traceability"]:
        errors.append("invalid acceptance_status: " + str(record.get("acceptance_status")))

    return errors


def validate_record_references(repository_root: Path, record: dict) -> list:
    errors = []
    for field in ("implementation", "test", "evidence", "decision", "requirement", "implementation_refs", "test_refs"):
        value = record.get(field)
        if not value:
            continue
        values = value if isinstance(value, list) else [value]
        for reference in values:
            if isinstance(reference, str) and ("/" in reference or "." in reference):
                if not (repository_root / reference).exists():
                    errors.append(f"missing reference: {reference}")
    return errors
