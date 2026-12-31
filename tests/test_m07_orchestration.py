import json
import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from core.model_orchestrator import ModelOrchestrator
from core.env_config import load_local_environment
from core.model_provider import (
    ModelRequest,
    MockProvider,
    OpenAIResponsesProvider,
    ProviderAdapter,
    ProviderFailure,
)
from core.specialist_coordinator import (
    SpecialistCoordinator,
    select_specialists,
    validate_specialist_output,
)
from core.task_classifier import classify_task
from core.workflow_engine import execute_workflow


class SpecialistCoordinatorTests(unittest.TestCase):
    def test_routes_in_dependency_order(self):
        task = "Implement ESP8266 UART firmware integration"
        specialists = select_specialists(task, classify_task(task))
        self.assertEqual(
            specialists,
            ["hardware_engineer", "firmware_engineer", "integration_engineer"],
        )

    def test_rejects_missing_outputs_and_unsubmitted_citations(self):
        errors = validate_specialist_output(
            "hardware_engineer",
            {"hardware_design": {}, "citations": ["not-submitted.md"]},
            [{"path": "BOARD_PROFILE.md"}],
        )
        self.assertTrue(any("evidence_requirements" in error for error in errors))
        self.assertTrue(any("risk_assessment" in error for error in errors))
        self.assertTrue(any("not-submitted.md" in error for error in errors))

    def test_fails_dependency_chain_and_requires_hardware_approval(self):
        class InvalidFirstResponse(ProviderAdapter):
            def complete(self, request, model_tier):
                return {
                    "status": "passed",
                    "provider": "test",
                    "model": "test",
                    "content": {},
                    "usage": {"observable": False, "provider_reported": False},
                }

        task = "Implement and validate ESP8266 UART firmware integration"
        classification = classify_task(task)
        result = SpecialistCoordinator(ModelOrchestrator(InvalidFirstResponse())).run(
            task,
            classification,
            [{"path": "BOARD_PROFILE.md", "content": "verified status: unverified"}],
        )
        self.assertEqual(result["history"][0]["specialist"], "hardware_engineer")
        self.assertEqual(result["history"][1]["status"], "blocked")
        self.assertEqual(result["history"][2]["status"], "blocked")
        self.assertTrue(result["human_approval_required"])
        self.assertEqual(result["approval_status"], "pending")
        self.assertEqual(result["requirement_coverage"]["status"], "not_assessed")

    def test_context_budget_is_enforced_before_provider_call(self):
        class CapturingProvider(ProviderAdapter):
            received_context = None

            def complete(self, request, model_tier):
                self.received_context = request.context
                return MockProvider().complete(request, model_tier)

        provider = CapturingProvider()
        task = "Implement ESP8266 firmware driver"
        context = [
            {"path": "small.md", "content": "ok"},
            {"path": "large.md", "content": "x" * 100},
        ]
        result = SpecialistCoordinator(ModelOrchestrator(provider), max_context_chars=30).run(
            task, classify_task(task), context,
        )
        self.assertEqual([item["path"] for item in provider.received_context], ["small.md"])
        self.assertIn("large.md", result["context_budget"]["deferred"])

    def test_workflow_attaches_coordinated_trace(self):
        task = "Implement ESP8266 firmware driver"
        report = execute_workflow(
            task,
            ROOT,
            specialist_coordinator=SpecialistCoordinator(ModelOrchestrator(MockProvider())),
        )
        self.assertEqual(report["model_integration"], "provider-neutral-foundation")
        self.assertEqual(
            report["specialist_orchestration"]["specialists"],
            ["hardware_engineer", "firmware_engineer"],
        )
        self.assertEqual(len(report["project_state"]["specialist_runs"]), 1)
            self.assertEqual(
                report["specialist_orchestration"]["engineering_acceptance"],
                "pending_independent_verification",
            )
            self.assertTrue(all(
                entry["status"] == "unverified"
                for entry in report["specialist_orchestration"]["history"]
            ))


class RetryingProvider(ProviderAdapter):
    def __init__(self):
        self.calls = 0

    def complete(self, request, model_tier):
        self.calls += 1
        if self.calls == 1:
            raise ProviderFailure("rate limited", code="http_429", retryable=True)
        return MockProvider().complete(request, model_tier)


class ProviderAdapterTests(unittest.TestCase):
    def test_local_env_loads_without_overriding_shell_values(self):
        with tempfile.TemporaryDirectory() as temporary_directory:
            env_file = Path(temporary_directory) / ".env"
            env_file.write_text(
                "OPENAI_API_KEY=file-test-key\nOPENAI_MODEL=file-model\n",
                encoding="utf-8",
            )
            with patch.dict(os.environ, {"OPENAI_API_KEY": "shell-test-key"}, clear=True):
                self.assertTrue(load_local_environment(Path(temporary_directory)))
                self.assertEqual(os.environ["OPENAI_API_KEY"], "shell-test-key")
                self.assertEqual(os.environ["OPENAI_MODEL"], "file-model")

    def test_retries_only_retryable_provider_failure(self):
        provider = RetryingProvider()
        result = ModelOrchestrator(provider, max_retries=1).execute(
            "Implement UART firmware", [], "firmware_engineer",
            classify_task("Implement UART firmware"),
        )
        self.assertEqual(provider.calls, 2)
        self.assertEqual(result["status"], "passed")

    def test_openai_adapter_parses_provider_usage(self):
        class FakeResponse:
            def __enter__(self):
                return self

            def __exit__(self, *args):
                return False

            def read(self):
                return json.dumps({
                    "model": "test-model",
                    "output_text": '{"answer":"ok"}',
                    "usage": {"input_tokens": 12, "output_tokens": 4},
                }).encode("utf-8")

        provider = OpenAIResponsesProvider(model="test-model", api_key="test-key")
        with patch("core.model_provider.urlopen", return_value=FakeResponse()):
            result = provider.complete(ModelRequest("Test request", []), "light")
        self.assertEqual(result["provider"], "openai")
        self.assertEqual(result["usage"]["input_tokens"], 12)
        self.assertEqual(result["usage"]["output_tokens"], 4)
        self.assertIsNone(result["usage"]["measured_cost"])

    def test_openai_adapter_requires_environment_credential(self):
        with patch.dict("os.environ", {}, clear=True):
            with self.assertRaises(ValueError):
                OpenAIResponsesProvider()


if __name__ == "__main__":
    unittest.main()