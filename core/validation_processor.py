"""Normalize build/test/physical validation results without inferring higher evidence."""

ALLOWED_RUN_STATES = {"passed", "failed", "not-run", "inconclusive"}
ALLOWED_VERIFICATION_LEVELS = {"V0", "V1", "V2", "V3"}


def process_validation(record: dict) -> dict:
    if not isinstance(record, dict):
        raise ValueError("validation record must be a mapping")

    required = ("id", "type", "status", "verification_level")
    missing = [key for key in required if key not in record]
    if missing:
        raise ValueError("missing validation fields: " + ", ".join(missing))

    status = record["status"]
    level = record["verification_level"]
    if status not in ALLOWED_RUN_STATES:
        raise ValueError("invalid validation status: " + str(status))
    if level not in ALLOWED_VERIFICATION_LEVELS:
        raise ValueError("invalid verification level: " + str(level))

    physical_claim = bool(record.get("physical_claim", False))
    if physical_claim and level != "V3":
        raise ValueError("physical_claim requires verification_level V3")

    return {
        "id": record["id"],
        "type": record["type"],
        "status": status,
        "verification_level": level,
        "physical_claim": physical_claim,
        "artifact": record.get("artifact"),
        "notes": record.get("notes", ""),
    }
