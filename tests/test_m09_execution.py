import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from core.benchmarking import compare_execution_modes, summarize_model_runs
from core.engineering_qa import verify_claim_citations, verify_requirement_coverage
from core.firmware_generation import generate_and_verify_firmware
from core.generated_code_verifier import (
    inspect_esp8266_gpio_claims,
    validate_candidate_files,
    verify_generated_firmware,
)


class GeneratedCodeBoundaryTests(unittest.TestCase):
    def test_generation_result_is_sent_to_verifier_without_acceptance(self):
        class FakeOrchestrator:
            def execute(self, task, context, specialist, classification, metadata=None):
                self.metadata = metadata
                self.context = context
                self.files = {"src/main.cpp": "int main() { return 0; }\n"}
                return {
                    "status": "passed", "provider": "test", "model": "test-model",
                    "content": {
                        "files": self.files,
                        "citations": [context[0]["path"]],
                        "uncertainties": ["Requires independent build and hardware review."],
                    },
                    "usage": {"observable": False, "provider_reported": False},
                }

        orchestrator = FakeOrchestrator()
        verification = {
            "status": "passed", "accepted": False,
            "engineering_acceptance": "pending_human_review",
            "staging_only": True, "original_project_modified": False, "checks": {},
        }
        with patch("core.firmware_generation.verify_generated_firmware", return_value=verification) as verifier:
            result = generate_and_verify_firmware(
                "Add a harmless bounded-loop diagnostic example",
                orchestrator,
                ROOT,
            )
        self.assertTrue(result["candidate_verified"])
        self.assertEqual(result["engineering_acceptance"], "pending_human_review")
        self.assertEqual(result["model_calls"], 1)
        self.assertEqual(result["correction_cycles"], 0)
        self.assertEqual(verifier.call_args.args[0], orchestrator.files)

    def test_candidate_path_traversal_and_project_metadata_are_rejected(self):
        errors = validate_candidate_files({
            "../scripts/caeea.py": "print('no')",
            "platformio.ini": "[env]",
        })
        self.assertTrue(any("traverse" in error for error in errors))
        self.assertTrue(any("outside approved" in error for error in errors))

    def test_candidate_size_limit_is_enforced(self):
        errors = validate_candidate_files({"src/main.cpp": "x" * 256_001})
        self.assertTrue(any("maximum total size" in error for error in errors))

    def test_gpio_flash_and_interrupt_constraints_are_detected(self):
        review = inspect_esp8266_gpio_claims({
            "src/main.cpp": "constexpr int sensorPin = GPIO_NUM_9;\nattachInterrupt(GPIO_NUM_16, handler, RISING);",
        })
        self.assertEqual(review["status"], "rejected")
        self.assertTrue(any(item["gpio"] == 9 for item in review["findings"]))
        self.assertTrue(any(item["gpio"] == 16 for item in review["findings"]))

    def test_boot_strap_use_requires_human_review(self):
        review = inspect_esp8266_gpio_claims({"include/pins.h": "constexpr int kStatusGpio = 2;"})
        self.assertEqual(review["status"], "human_review_required")

    def test_candidate_checks_use_temporary_copy_only(self):
        original = ROOT / "reference" / "esp8266-gpio" / "include" / "led_policy.h"
        original_before = original.read_text(encoding="utf-8")
        observed_staged_projects = []

        def fake_command(command, cwd):
            if "-d" in command:
                staged = Path(command[command.index("-d") + 1])
                self.assertTrue(staged.is_dir())
                self.assertNotEqual(staged, ROOT / "reference" / "esp8266-gpio")
                observed_staged_projects.append(staged)
            return {
                "status": "passed", "exit_code": 0, "command": command,
                "stdout": "", "stderr": "", "duration_seconds": 0.01,
            }

        with patch("core.generated_code_verifier.shutil.which", side_effect=lambda name: "/usr/bin/" + name), \
             patch("core.generated_code_verifier.run_command", side_effect=fake_command):
            result = verify_generated_firmware({"src/main.cpp": "int main() { return 0; }\n"}, ROOT)

        self.assertEqual(result["status"], "passed")
        self.assertFalse(result["accepted"])
        self.assertTrue(result["staging_only"])
        self.assertTrue(result["original_project_modified"] is False)
        self.assertEqual(original.read_text(encoding="utf-8"), original_before)
        self.assertTrue(observed_staged_projects)


class EvidenceAndCostTests(unittest.TestCase):
    def test_claim_citations_must_resolve_inside_repository(self):
        result = verify_claim_citations([
            {"claim": "Pin mapping is in the local knowledge base", "citations": ["docs/Knowledge_Base/GPIO_PIN_MAPPING.md"]},
            {"claim": "unsupported", "citations": ["../../etc/passwd"]},
        ], ROOT)
        self.assertEqual(result["status"], "inconclusive")
        self.assertEqual(result["claims"][0]["status"], "cited")
        self.assertEqual(result["claims"][1]["status"], "rejected")
        self.assertEqual(result["technical_correctness"], "not_automatically_verified")

    def test_requirement_coverage_needs_linked_passed_validation(self):
        result = verify_requirement_coverage(
            [{"id": "REQ-1"}, {"id": "REQ-2"}],
            [{"id": "VAL-1", "status": "passed", "requirement_ids": ["REQ-1"]}],
        )
        self.assertEqual(result["status"], "incomplete")
        self.assertEqual(result["requirements"][0]["status"], "covered")
        self.assertEqual(result["requirements"][1]["status"], "uncovered")

    def test_cost_summary_never_invents_unknown_values(self):
        result = summarize_model_runs([
            {
                "response": {"provider": "openai", "usage": {
                    "provider_reported": True, "input_tokens": 30, "output_tokens": 10,
                    "estimated_cost": 0.02, "measured_cost": None,
                }},
                "correction_cycles": 1,
                "engineering_acceptance": "accepted",
            },
            {"response": {"provider": "mock", "usage": {"provider_reported": False}}},
        ])
        self.assertEqual(result["model_calls"], 2)
        self.assertEqual(result["input_tokens"], 30)
        self.assertEqual(result["output_tokens"], 10)
        self.assertEqual(result["estimated_cost"], 0.02)
        self.assertIsNone(result["measured_cost"])
        self.assertEqual(result["cost_per_accepted_outcome"], None)
        self.assertEqual(result["correction_cycles"], 1)

    def test_single_and_multi_specialist_benchmark_reports_deltas(self):
        comparison = compare_execution_modes(
            [{"response": {"provider": "mock", "usage": {"provider_reported": False}}}],
            [
                {"response": {"provider": "openai", "usage": {
                    "provider_reported": True, "input_tokens": 30, "output_tokens": 8,
                    "estimated_cost": 0.01, "measured_cost": 0.008,
                }}, "engineering_acceptance": "accepted"},
                {"response": {"provider": "openai", "usage": {
                    "provider_reported": True, "input_tokens": 20, "output_tokens": 4,
                    "estimated_cost": 0.005, "measured_cost": 0.004,
                }}},
            ],
        )
        self.assertEqual(comparison["multi_minus_single"]["model_calls"], 1)
        self.assertEqual(comparison["multi_specialist"]["input_tokens"], 50)
        self.assertEqual(comparison["multi_specialist"]["measured_cost"], 0.012)
        self.assertEqual(comparison["multi_specialist"]["accepted_outcomes"], 1)


if __name__ == "__main__":
    unittest.main()
