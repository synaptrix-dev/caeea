import time
import unittest
from pathlib import Path

import sys
ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from core.task_classifier import classify_task
from core.model_provider import MockProvider, ProviderAdapter, ModelRequest
from core.model_orchestrator import ModelOrchestrator
from core.context_budget import estimate_context_size, enforce_context_budget
from core.context_selector import select_context_with_budget
from core.specialist_contracts import SPECIALISTS, get_specialist, validate_specialist_request
from core.usage_records import create_usage_record
from core.workflow_engine import execute_workflow


class MockProviderTests(unittest.TestCase):
    def test_mock_provider_returns_structured_response(self):
        response = MockProvider().complete(ModelRequest("Summarize GPIO constraints", ["BOARD_PROFILE.md"]), "light")
        self.assertEqual(response["status"], "passed")
        self.assertEqual(response["provider"], "mock")
        self.assertFalse(response["usage"]["observable"])

    def test_mock_provider_rejects_unknown_tier(self):
        response = MockProvider().complete(ModelRequest("Test", []), "unknown")
        self.assertEqual(response["status"], "failed")
        self.assertEqual(response["error"]["code"], "unsupported_tier")


class SlowProvider(ProviderAdapter):
    def complete(self, request: ModelRequest, model_tier: str) -> dict:
        time.sleep(0.2)
        return {"status": "passed"}


class FailingProvider(ProviderAdapter):
    def complete(self, request: ModelRequest, model_tier: str) -> dict:
        raise RuntimeError("provider unavailable")


class OrchestratorTests(unittest.TestCase):
    def test_l0_uses_deterministic_tools(self):
        classification = classify_task("Format the architecture document")
        plan = ModelOrchestrator(MockProvider()).plan(classification)
        self.assertEqual(plan["strategy"], "deterministic")

    def test_l2_uses_standard_reasoning(self):
        classification = classify_task("Integrate an ESP8266 UART peripheral driver")
        plan = ModelOrchestrator(MockProvider()).plan(classification)
        self.assertIn(plan["model_tier"], {"standard", "advanced"})

    def test_risk_escalates_verification(self):
        classification = classify_task("Debug an unknown board high voltage actuator motor")
        plan = ModelOrchestrator(MockProvider()).plan(classification)
        self.assertEqual(plan["model_tier"], "advanced")
        self.assertIn("human_gate", plan["verification"])

    def test_timeout_is_structured(self):
        result = ModelOrchestrator(SlowProvider(), timeout_seconds=0.01).execute(
            "Implement interrupt timing", ["board.md"], "firmware_engineer",
            classify_task("Implement interrupt timing and concurrency"),
        )
        self.assertEqual(result["status"], "timeout")

    def test_provider_exception_is_structured_by_orchestrator(self):
        from core.model_provider import ProviderFailure
        with self.assertRaises(ProviderFailure):
            ModelOrchestrator(FailingProvider()).execute(
                "Implement GPIO", [], "firmware_engineer",
                classify_task("Implement GPIO firmware"),
            )


class ContextBudgetTests(unittest.TestCase):
    def test_duplicate_context_eliminated(self):
        items = [{"path": "A.md", "content": "same"}, {"path": "A.md", "content": "same"}]
        estimate = estimate_context_size(items)
        self.assertEqual(estimate["item_count"], 1)
        self.assertEqual(estimate["duplicate_count"], 1)

    def test_budget_defers_large_context(self):
        result = enforce_context_budget([{"path": "A.md", "content": "x" * 30}], max_chars=10)
        self.assertEqual(result["selected"], [])
        self.assertEqual(result["deferred"], ["A.md"])

    def test_repository_context_budget(self):
        result = select_context_with_budget(
            classify_task("Review ESP8266 GPIO hardware constraints"), ROOT, max_chars=5000,
        )
        self.assertIn("selected", result)
        self.assertLessEqual(result["budget"]["estimated_chars"], 5000)


class SpecialistTests(unittest.TestCase):
    def test_seven_specialist_contracts_exist(self):
        self.assertEqual(len(SPECIALISTS), 7)

    def test_specialist_request_validation(self):
        errors = validate_specialist_request({
            "task": "Review GPIO", "specialist": "firmware_engineer",
            "context": ["GPIO_PIN_MAPPING.md"], "inputs": {}, "quality_requirements": {},
        })
        self.assertEqual(errors, [])


class UsageTests(unittest.TestCase):
    def test_mock_usage_does_not_invent_cost(self):
        response = MockProvider().complete(ModelRequest("Test", []), "light")
        record = create_usage_record(response, "TASK-001")
        self.assertFalse(record["provider_usage_observable"])
        self.assertIsNone(record["input_tokens"])
        self.assertIsNone(record["credits"])
        self.assertIsNone(record["estimated_cost"])


class WorkflowIntegrationTests(unittest.TestCase):
    def test_optional_mock_orchestration_is_attached(self):
        report = execute_workflow(
            "Explain ESP8266 GPIO pin mapping",
            ROOT,
            model_orchestrator=ModelOrchestrator(MockProvider()),
        )
        self.assertEqual(report["model_integration"], "provider-neutral-foundation")
        self.assertIsNotNone(report["model_response"])


if __name__ == "__main__":
    unittest.main()
