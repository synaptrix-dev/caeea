import contextlib
import io
import json
import os
import sys
import unittest
from pathlib import Path
from urllib.error import URLError
from unittest.mock import Mock, patch

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from core.model_provider import ProviderFailure
from scripts import provider_preflight


class ProviderPreflightTests(unittest.TestCase):
    def run_main(self, arguments):
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            provider_preflight.main(arguments)
        return json.loads(output.getvalue())

    def test_default_mode_is_offline(self):
        offline_result = {
            "authorization": "not_verified",
            "api_key_state": "set",
            "live_call_allowed": False,
        }
        with patch.object(provider_preflight, "load_local_environment") as load_environment, \
                patch.object(provider_preflight, "provider_preflight", return_value=offline_result), \
                patch.object(provider_preflight, "OpenAIResponsesProvider") as provider:
            report = self.run_main([])

        self.assertEqual(report, offline_result)
        load_environment.assert_called_once_with(provider_preflight.ROOT)
        provider.assert_not_called()

    def test_live_success_makes_one_minimal_standard_request(self):
        provider = Mock()
        provider.model = "test-model"
        provider.complete.return_value = {
            "status": "passed",
            "request_id": "REQ-TEST-123",
            "model": "test-model",
            "content": {"summary": "sensitive response content"},
            "usage": {"input_tokens": 11, "output_tokens": 4},
            "execution_time_seconds": 0.125,
        }
        with patch.dict(os.environ, {"OPENAI_API_KEY": "mock-key", "OPENAI_MODEL": "test-model"}), \
                patch.object(provider_preflight, "load_local_environment"), \
                patch.object(provider_preflight, "OpenAIResponsesProvider", return_value=provider) as provider_factory:
            report = self.run_main(["--live"])

        provider_factory.assert_called_once_with()
        provider.complete.assert_called_once()
        request = provider.complete.call_args.args[0]
        self.assertEqual(request.task, "Return a short JSON confirmation that this preflight request was received.")
        self.assertEqual(request.context, [])
        self.assertEqual(request.specialist, "system_architect")
        self.assertEqual(request.timeout_seconds, 20)
        self.assertEqual(request.metadata["required_outputs"], ["summary", "citations", "uncertainties"])
        self.assertEqual(provider.complete.call_args.kwargs["model_tier"], "standard")
        self.assertEqual(report["authorization"], "verified")
        self.assertEqual(report["provider_result"], "success")
        self.assertEqual(report["request_id"], "REQ-TEST-123")
        self.assertEqual(report["input_tokens"], 11)
        self.assertEqual(report["output_tokens"], 4)
        self.assertEqual(report["execution_duration_seconds"], 0.125)
        self.assertNotIn("sensitive response content", json.dumps(report))
        self.assertNotIn("mock-key", json.dumps(report))

    def test_http_401_and_403_do_not_verify_authorization(self):
        for status in (401, 403):
            with self.subTest(status=status):
                provider = Mock()
                provider.complete.side_effect = ProviderFailure(
                    "private response body must not appear", code=f"http_{status}"
                )
                with patch.dict(os.environ, {"OPENAI_API_KEY": "mock-key"}), \
                        patch.object(provider_preflight, "load_local_environment"), \
                        patch.object(provider_preflight, "OpenAIResponsesProvider", return_value=provider):
                    report = self.run_main(["--live"])

                provider.complete.assert_called_once()
                self.assertEqual(report["authorization"], "not_verified")
                self.assertEqual(report["provider_result"], f"http_{status}")
                self.assertEqual(report["http_status"], status)
                self.assertNotIn("private response body", json.dumps(report))

    def test_timeout_is_redacted_and_not_verified(self):
        provider = Mock()
        provider.complete.side_effect = TimeoutError("sensitive timeout details")
        with patch.dict(os.environ, {"OPENAI_API_KEY": "mock-key"}), \
                patch.object(provider_preflight, "load_local_environment"), \
                patch.object(provider_preflight, "OpenAIResponsesProvider", return_value=provider):
            report = self.run_main(["--live"])

        provider.complete.assert_called_once()
        self.assertEqual(report["authorization"], "not_verified")
        self.assertEqual(report["provider_result"], "timeout")
        self.assertNotIn("sensitive timeout details", json.dumps(report))

    def test_connection_error_is_redacted_and_not_verified(self):
        provider = Mock()
        provider.complete.side_effect = URLError("sensitive connection details")
        with patch.dict(os.environ, {"OPENAI_API_KEY": "mock-key"}), \
                patch.object(provider_preflight, "load_local_environment"), \
                patch.object(provider_preflight, "OpenAIResponsesProvider", return_value=provider):
            report = self.run_main(["--live"])

        provider.complete.assert_called_once()
        self.assertEqual(report["authorization"], "not_verified")
        self.assertEqual(report["provider_result"], "connection_error")
        self.assertNotIn("sensitive connection details", json.dumps(report))

    def test_missing_credentials_do_not_construct_provider(self):
        with patch.dict(os.environ, {}, clear=True), \
                patch.object(provider_preflight, "load_local_environment"), \
                patch.object(provider_preflight, "OpenAIResponsesProvider") as provider:
            report = self.run_main(["--live"])

        provider.assert_not_called()
        self.assertEqual(report["api_key_state"], "empty")
        self.assertEqual(report["authorization"], "not_verified")
        self.assertEqual(report["provider_result"], "missing_credentials")


if __name__ == "__main__":
    unittest.main()
