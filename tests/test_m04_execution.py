import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from core.execution_tools import interpret_host_test, parse_memory_report, run_command
from core.hardware_intake import confirm_physical_intake, create_physical_intake
from core.workflow_engine import execute_workflow


class ExecutionToolTests(unittest.TestCase):
    def test_successful_command_capture(self):
        result = run_command([sys.executable, "-c", "print('hello')"], ROOT)
        self.assertEqual(result["status"], "passed")
        self.assertEqual(result["exit_code"], 0)
        self.assertIn("hello", result["stdout"])

    def test_failed_command_capture(self):
        result = run_command([sys.executable, "-c", "raise SystemExit(7)"], ROOT)
        self.assertEqual(result["status"], "failed")
        self.assertEqual(result["exit_code"], 7)

    def test_missing_executable_is_not_run(self):
        result = run_command(["caeea-command-that-does-not-exist"], ROOT)
        self.assertEqual(result["status"], "not-run")
        self.assertIsNone(result["exit_code"])

    def test_memory_report_parser(self):
        parsed = parse_memory_report("RAM:   [======    ]  25.0% (used 20480 bytes)\nFlash: [===       ] 30.0% (used 300000 bytes)")
        self.assertIsNotNone(parsed["ram_report"])
        self.assertIsNotNone(parsed["flash_report"])

    def test_host_result_never_claims_hardware(self):
        result = interpret_host_test(run_command([sys.executable, "-c", "print('passed')"], ROOT))
        self.assertEqual(result["verification_level"], "V1")
        self.assertFalse(result["physical_claim"])


class PhysicalIntakeTests(unittest.TestCase):
    def test_pending_intake_is_not_confirmed(self):
        record = create_physical_intake("ESP8266 LoLin V3", "Observe D4 LED", "LED is active-low")
        self.assertEqual(record["status"], "pending-human-confirmation")
        self.assertFalse(record["human_confirmed"])
        self.assertFalse(record["physical_claim"])

    def test_confirmation_requires_evidence(self):
        record = create_physical_intake("ESP8266 LoLin V3", "Observe D4 LED", "LED is active-low")
        with self.assertRaises(ValueError):
            confirm_physical_intake(record, "Engineer", "visual", "LED observed", "passed", [])

    def test_confirmation_is_explicit_and_human_controlled(self):
        record = create_physical_intake("ESP8266 LoLin V3", "Observe D4 LED", "LED is active-low")
        confirmed = confirm_physical_intake(record, "Engineer", "visual observation", "GPIO LOW lit LED", "passed", ["photo.jpg"])
        self.assertTrue(confirmed["human_confirmed"])
        self.assertTrue(confirmed["physical_claim"])


class IntegrationTests(unittest.TestCase):
    def test_pending_physical_record_blocks_workflow(self):
        with tempfile.TemporaryDirectory() as temp:
            temp_root = Path(temp)
            physical = temp_root / "physical.json"
            physical.write_text(json.dumps(create_physical_intake("ESP8266 LoLin V3", "Upload LED test", "LED responds")), encoding="utf-8")
            report = execute_workflow("Validate ESP8266 GPIO physically", ROOT, validation_path=physical)
        self.assertFalse(report["physical_validation_performed"])
        self.assertEqual(report["status"], "blocked")

    def test_confirmed_physical_record_requires_human_flag(self):
        record = create_physical_intake("ESP8266 LoLin V3", "Upload LED test", "LED responds")
        confirmed = confirm_physical_intake(record, "Engineer", "video", "D4 behaved active-low", "passed", ["video.mp4"])
        with tempfile.TemporaryDirectory() as temp:
            temp_root = Path(temp)
            physical = temp_root / "physical.json"
            physical.write_text(json.dumps(confirmed), encoding="utf-8")
            report = execute_workflow("Validate ESP8266 GPIO physically", ROOT, validation_path=physical)
        self.assertTrue(report["physical_validation_performed"])
        self.assertEqual(report["acceptance_status"], "verified")

    def test_cli_build_is_not_run_without_platformio_config(self):
        completed = subprocess.run(
            [sys.executable, str(ROOT / "scripts" / "caeea.py"), "execute-build", "--project", str(ROOT)],
            cwd=ROOT,
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(completed.returncode, 0, completed.stderr)
        output = json.loads(completed.stdout)
        self.assertEqual(output["status"], "not-run")
        self.assertFalse(output["physical_claim"])


if __name__ == "__main__":
    unittest.main()
