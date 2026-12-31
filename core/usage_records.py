"""Observed usage and quality records. Values remain unknown unless exposed."""

import json
import uuid
from datetime import datetime, timezone
from pathlib import Path


def utc_now():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def create_usage_record(response: dict, task_id: str = None, correction_cycles: int = 0, accepted: bool = False) -> dict:
    if not isinstance(response, dict):
        raise ValueError("response must be a mapping")
    usage = response.get("usage") or {}
    return {
        "id": "USE-" + uuid.uuid4().hex[:12].upper(),
        "task_id": task_id,
        "provider": response.get("provider"),
        "model": response.get("model"),
        "status": response.get("status"),
        "context_size_estimate": None,
        "input_tokens": usage.get("input_tokens") if usage.get("provider_reported") else None,
        "output_tokens": usage.get("output_tokens") if usage.get("provider_reported") else None,
        "credits": usage.get("credits") if usage.get("provider_reported") else None,
        "estimated_cost": usage.get("estimated_cost") if usage.get("provider_reported") else None,
        "measured_cost": usage.get("measured_cost") if usage.get("provider_reported") else None,
        "execution_time_seconds": response.get("execution_time_seconds"),
        "correction_cycles": correction_cycles,
        "accepted_engineering_outcome": accepted,
        "validation_quality": "unvalidated" if not accepted else "accepted",
        "provider_usage_observable": bool(usage.get("observable", False)),
        "recorded_at": utc_now(),
    }


def write_usage_record(record: dict, path: Path) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(record, indent=2) + "\n", encoding="utf-8")
    return path
