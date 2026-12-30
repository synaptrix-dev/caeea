"""Human-controlled physical hardware evidence intake."""

import json
import uuid
from datetime import datetime, timezone
from pathlib import Path


def _utc_now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def create_physical_intake(board_identity: str, procedure: str, expected_result: str, supporting_evidence: list = None) -> dict:
    if not board_identity.strip() or not procedure.strip() or not expected_result.strip():
        raise ValueError("board_identity, procedure and expected_result are required")
    return {
        "id": "PHY-" + uuid.uuid4().hex[:12].upper(),
        "board_identity": board_identity,
        "board_revision": "unverified",
        "procedure": procedure,
        "expected_result": expected_result,
        "status": "pending-human-confirmation",
        "human_confirmed": False,
        "human_confirmed_by": None,
        "confirmation_method": None,
        "supporting_evidence": supporting_evidence or [],
        "physical_claim": False,
        "verification_level": "V3",
        "created_at": _utc_now(),
        "confirmed_at": None,
        "actual_result": None,
    }


def confirm_physical_intake(record: dict, confirmed_by: str, confirmation_method: str, actual_result: str, outcome: str, supporting_evidence: list) -> dict:
    if outcome not in {"passed", "failed", "inconclusive"}:
        raise ValueError("outcome must be passed, failed or inconclusive")
    if not confirmed_by.strip() or not confirmation_method.strip() or not actual_result.strip():
        raise ValueError("confirmed_by, confirmation_method and actual_result are required")
    if not supporting_evidence:
        raise ValueError("at least one supporting evidence reference is required")

    updated = dict(record)
    updated.update({
        "status": outcome,
        "human_confirmed": True,
        "human_confirmed_by": confirmed_by,
        "confirmation_method": confirmation_method,
        "supporting_evidence": supporting_evidence,
        "actual_result": actual_result,
        "confirmed_at": _utc_now(),
        "physical_claim": outcome == "passed",
    })
    return updated


def write_hardware_intake(record: dict, output_path: Path) -> Path:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(json.dumps(record, indent=2) + "\n", encoding="utf-8")
    return output_path


def read_hardware_intake(path: Path) -> dict:
    record = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(record, dict):
        raise ValueError("hardware intake must be a JSON object")
    return record
