"""Cost-aware policy and provider-neutral model orchestration."""

from concurrent.futures import ThreadPoolExecutor, TimeoutError
import time

from .model_provider import ModelRequest, ProviderFailure


POLICIES = {
    "L0": {"strategy": "deterministic", "model_tier": "deterministic", "verification": "tool_or_source_review"},
    "L1": {"strategy": "model_light", "model_tier": "light", "verification": "host_or_build"},
    "L2": {"strategy": "model_standard", "model_tier": "standard", "verification": "independent_review"},
    "L3": {"strategy": "model_advanced", "model_tier": "advanced", "verification": "independent_review_and_human_gate"},
}


class ModelOrchestrator:
    def __init__(self, provider, timeout_seconds=30, max_retries=2):
        if max_retries < 0:
            raise ValueError("max_retries cannot be negative")
        self.provider = provider
        self.timeout_seconds = timeout_seconds
        self.max_retries = max_retries

    def plan(self, classification: dict) -> dict:
        if not isinstance(classification, dict):
            raise ValueError("classification must be a mapping")
        complexity = classification.get("complexity", "L0")
        risk = classification.get("risk", "R0")
        policy = dict(POLICIES.get(complexity, POLICIES["L0"]))

        if risk in {"R2", "R3"}:
            policy["verification"] = "independent_review_and_human_gate"
            if complexity == "L0":
                policy = dict(POLICIES["L1"])
        if risk == "R3" or classification.get("physical_hardware_required"):
            policy["verification"] = "independent_review_and_human_gate"

        policy["automatic_model_switching"] = False
        policy["provider_selection"] = "single configured provider adapter"
        return policy

    def execute(self, task: str, context: list, specialist: str, classification: dict, metadata: dict = None) -> dict:
        plan = self.plan(classification)
        if plan["model_tier"] == "deterministic":
            return {
                "status": "passed",
                "provider": "none",
                "model": None,
                "content": {"summary": "Handled by deterministic tools", "strategy": "deterministic"},
                "usage": {"observable": False, "provider_reported": False, "input_tokens": None, "output_tokens": None, "credits": None, "estimated_cost": None},
                "plan": plan,
            }

        request = ModelRequest(
            task,
            context,
            specialist=specialist,
            timeout_seconds=self.timeout_seconds,
            metadata=metadata,
        )
        for attempt in range(self.max_retries + 1):
            executor = ThreadPoolExecutor(max_workers=1)
            future = executor.submit(self.provider.complete, request, plan["model_tier"])
            try:
                result = future.result(timeout=self.timeout_seconds)
            except TimeoutError:
                future.cancel()
                executor.shutdown(wait=False, cancel_futures=True)
                return {
                    "status": "timeout",
                    "provider": "none",
                    "model": None,
                    "content": {"summary": "Model provider request timed out", "strategy": plan["strategy"]},
                    "usage": {"observable": False, "provider_reported": False, "input_tokens": None, "output_tokens": None, "credits": None, "estimated_cost": None},
                    "plan": plan,
                }
            except ProviderFailure as error:
                executor.shutdown(wait=True)
                if error.retryable and attempt < self.max_retries:
                    time.sleep(0.25 * (2 ** attempt))
                    continue
                raise
            except Exception as error:
                executor.shutdown(wait=True)
                raise ProviderFailure(str(error))
            else:
                executor.shutdown(wait=True)
                break
        if not isinstance(result, dict):
            raise ProviderFailure("provider returned no structured response")
        if result.get("status") not in {"passed", "failed", "timeout", "inconclusive"}:
            raise ProviderFailure("provider returned an invalid status")
        result["plan"] = plan
        return result
