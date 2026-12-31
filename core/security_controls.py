"""Defensive handling for untrusted context and model-requested tools."""

import re
from pathlib import PurePosixPath


SECRET_ASSIGNMENT = re.compile(
    r"(?im)(\b(?:[A-Z0-9_]*(?:API[_-]?KEY|TOKEN|SECRET|PASSWORD|CREDENTIAL)[A-Z0-9_]*)\b\s*[=:]\s*)([^\s,;]+)"
)
SECRET_TOKEN = re.compile(r"(?i)\b(?:sk-[A-Za-z0-9_-]{12,}|Bearer\s+[A-Za-z0-9._~-]+)")
SECRET_VALUE = "[REDACTED]"


def redact_sensitive_value(value):
    if isinstance(value, str):
        value = SECRET_ASSIGNMENT.sub(r"\1" + SECRET_VALUE, value)
        return SECRET_TOKEN.sub(SECRET_VALUE, value)
    if isinstance(value, list):
        return [redact_sensitive_value(item) for item in value]
    if isinstance(value, dict):
        redacted = {}
        for key, child in value.items():
            if re.search(r"(?i)(api[_-]?key|token|secret|password|credential)", str(key)):
                redacted[key] = SECRET_VALUE if child not in (None, "") else child
            else:
                redacted[key] = redact_sensitive_value(child)
        return redacted
    return value


def sanitize_model_context(context: list) -> list:
    """Remove secret files and redact credential-like assignments from context."""
    if not isinstance(context, list):
        raise ValueError("context must be a list")

    sanitized = []
    for item in context:
        if isinstance(item, str):
            sanitized.append(redact_sensitive_value(item))
            continue
        if not isinstance(item, dict):
            continue
        path = str(item.get("path", ""))
        filename = PurePosixPath(path.replace("\\", "/")).name.lower()
        if filename == ".env" or filename.startswith(".env.") and filename != ".env.example":
            continue
        copy = dict(item)
        if isinstance(copy.get("content"), str):
            copy["content"] = redact_sensitive_value(copy["content"])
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