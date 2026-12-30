#!/usr/bin/env python3
"""Validate CAEEA example JSON records with the standard library."""

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from core.record_validator import load_json, validate_record, validate_record_references

TYPE_BY_FILE = {
    "requirement": "requirement",
    "decision": "decision",
    "evidence": "evidence",
    "validation": "validation",
    "project_state": "project_state",
    "traceability": "traceability",
}


def main() -> int:
    failed = False
    records_dir = ROOT / "records" / "examples"
    for path in sorted(records_dir.glob("*.json")):
        try:
            record = load_json(path)
        except (json.JSONDecodeError, OSError) as error:
            print(f"FAIL {path.relative_to(ROOT)}: {error}")
            failed = True
            continue

        if str(record.get("id", "")).startswith("PHY-"):
            allowed_status = {"pending-human-confirmation", "passed", "failed", "inconclusive"}
            errors = []
            if record.get("status") not in allowed_status:
                errors.append("invalid physical validation status")
            if record.get("human_confirmed") is True and record.get("status") != "passed":
                errors.append("human confirmation is only valid with passed status")
            if record.get("physical_claim") and not record.get("human_confirmed"):
                errors.append("physical_claim requires human_confirmed")
            if record.get("physical_claim") and not record.get("supporting_evidence"):
                errors.append("physical_claim requires supporting_evidence")
            if record.get("verification_level") != "V3":
                errors.append("physical validation requires verification_level V3")
            if errors:
                print(f"FAIL {path.relative_to(ROOT)}:")
                for error in errors:
                    print(f"  - {error}")
                failed = True
            else:
                print(f"PASS {path.relative_to(ROOT)}")
            continue

        if str(record.get("id", "")).startswith("USE-"):
            errors = []
            if record.get("provider_usage_observable") is True:
                if record.get("input_tokens") is None and record.get("output_tokens") is None:
                    errors.append("provider_usage_observable requires at least one provider-reported usage field")
            if record.get("provider_usage_observable") is False:
                for field in ("input_tokens", "output_tokens", "credits", "estimated_cost"):
                    if record.get(field) is not None:
                        errors.append("unobservable usage field must be null: " + field)
            if errors:
                print(f"FAIL {path.relative_to(ROOT)}:")
                for error in errors:
                    print(f"  - {error}")
                failed = True
            else:
                print(f"PASS {path.relative_to(ROOT)}")
            continue

        if "validations" in record and isinstance(record["validations"], list):
            nested_errors = []
            for index, validation in enumerate(record["validations"]):
                nested_errors += [f"validations[{index}]: {error}" for error in validate_record("validation", validation)]
                nested_errors += [f"validations[{index}]: {error}" for error in validate_record_references(ROOT, validation)]
            if nested_errors:
                print(f"FAIL {path.relative_to(ROOT)}:")
                for error in nested_errors:
                    print(f"  - {error}")
                failed = True
            else:
                print(f"PASS {path.relative_to(ROOT)}")
            continue

        record_type = next((name for name in TYPE_BY_FILE if name in path.stem), None)
        if record_type is None:
            print(f"FAIL {path.relative_to(ROOT)}: cannot infer record type")
            failed = True
            continue

        errors = validate_record(record_type, record)
        errors += validate_record_references(ROOT, record)
        if errors:
            print(f"FAIL {path.relative_to(ROOT)}:")
            for error in errors:
                print(f"  - {error}")
            failed = True
        else:
            print(f"PASS {path.relative_to(ROOT)}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
