"""Provider-neutral model interfaces and a deterministic mock provider."""

import time
import uuid
from abc import ABC, abstractmethod


class ModelRequest:
    def __init__(self, task: str, context: list, specialist: str = "system_architect", timeout_seconds: int = 30, metadata: dict = None):
        if not isinstance(task, str) or not task.strip():
            raise ValueError("task must be a non-empty string")
        self.task = task
        self.context = list(context)
        self.specialist = specialist
        self.timeout_seconds = timeout_seconds
        self.metadata = dict(metadata or {})

    def to_dict(self) -> dict:
        return {
            "request_id": "REQ-" + uuid.uuid4().hex[:12].upper(),
            "task": self.task,
            "context": self.context,
            "specialist": self.specialist,
            "timeout_seconds": self.timeout_seconds,
            "metadata": self.metadata,
        }


class ProviderAdapter(ABC):
    @abstractmethod
    def complete(self, request: ModelRequest, model_tier: str) -> dict:
        """Return a structured provider response."""


class MockProvider(ProviderAdapter):
    """Deterministic provider for tests. It never claims external usage or cost."""

    def __init__(self, supported_tiers=None):
        self.supported_tiers = set(supported_tiers or ("deterministic", "light", "standard", "advanced"))

    def complete(self, request: ModelRequest, model_tier: str) -> dict:
        if model_tier not in self.supported_tiers:
            return {
                "status": "failed",
                "error": {"code": "unsupported_tier", "message": "Model tier is not supported"},
                "usage": {"observable": False, "provider_reported": False},
            }

        started = time.monotonic()
        payload = request.to_dict()
        # A mock response is deliberately deterministic and non-authoritative.
        content = {
            "summary": "Mock reasoning response for: " + request.task,
            "specialist": request.specialist,
            "model_tier": model_tier,
            "evidence_needed": [],
            "cautions": ["Mock response has no engineering authority without validation."],
        }
        return {
            "status": "passed",
            "request_id": payload["request_id"],
            "provider": "mock",
            "model": "mock-" + model_tier,
            "content": content,
            "usage": {
                "observable": False,
                "provider_reported": False,
                "input_tokens": None,
                "output_tokens": None,
                "credits": None,
                "estimated_cost": None,
            },
            "execution_time_seconds": round(time.monotonic() - started, 6),
        }


class ProviderFailure(Exception):
    pass
