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
