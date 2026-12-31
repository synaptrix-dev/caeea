"""Defensive handling for untrusted context and model-requested tools."""

import re
from pathlib import PurePosixPath


SECRET_ASSIGNMENT = re.compile(
    r"(?im)(\b(?:[A-Z0-9_]*(?:API[_-]?KEY|TOKEN|SECRET|PASSWORD|CREDENTIAL)[A-Z0-9_]*)\b\s*[=:]\s*)([^\s,;]+)"
)
SECRET_VALUE = "[REDACTED]"


def sanitize_model_context(context: list) -> list:
    """Remove secret files and redact credential-like assignments from context."""
    if not isinstance(context, list):
        raise ValueError("context must be a list")

    sanitized = []
    for item in context:
        if isinstance(item, str):
            sanitized.append(SECRET_ASSIGNMENT.sub(r"\1" + SECRET_VALUE, item))
            continue
        if not isinstance(item, dict):
            continue
        path = str(item.get("path", ""))
        filename = PurePosixPath(path.replace("\\", "/")).name.lower()
        if filename == ".env" or filename.startswith(".env.") and filename != ".env.example":
            continue
        copy = dict(item)
        if isinstance(copy.get("content"), str):
            copy["content"] = SECRET_ASSIGNMENT.sub(r"\1" + SECRET_VALUE, copy["content"])
        sanitized.append(copy)
    return sanitized


def validate_model_tool_request(payload: dict) -> list:
    """Reject raw model-provided commands; execution requires named local tools."""
    if not isinstance(payload, dict):
        return ["tool request must be an object"]
    forbidden = {"command", "commands", "shell", "shell_command", "tool_calls", "execute_command"}
    return ["model-generated command execution is not supported: " + key for key in sorted(forbidden & payload.keys())]


def validate_registered_tool_request(payload: dict) -> list:
    if not isinstance(payload, dict):
        return ["registered tool request must be an object"]
    errors = []
    if set(payload) != {"tool", "arguments"}:
        errors.append("registered tool request must contain only tool and arguments")
    if payload.get("tool") not in {"host_test", "static_analysis", "firmware_build"}:
        errors.append("tool is not in the deterministic tool registry")
    if payload.get("arguments") != {}:
        errors.append("registered tools do not accept caller-supplied arguments")
    return errors