"""Redacted live-provider preflight and explicit verification controls."""

import os


def provider_preflight() -> dict:
    key = os.environ.get("OPENAI_API_KEY", "")
    model = os.environ.get("OPENAI_MODEL", "gpt-4.1-mini")
    key_state = "empty" if not key else "set"
    key_shape = "unknown"
    if key:
        key_shape = "project_or_service_key" if not key.startswith("sk-") else "secret_key_shape"
    return {
        "authorization": "not_verified",
        "api_key_state": key_state,
        "api_key_shape": key_shape,
        "model": model,
        "live_call_allowed": False,
        "credential_value": None,
        "next_action": "Correct the local key/project authorization outside source control, then explicitly rerun a live preflight.",
    }
