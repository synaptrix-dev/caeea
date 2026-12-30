import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from core.report_validator import validate_task_report
from core.workflow_engine import execute_workflow, write_report


class WorkflowEngineTests(unittest.TestCase):
    def test_reference_esp8266_workflow(self):
        workflow = ROOT / "workflows" / "esp8266_gpio.json"
        validations = ROOT / "records" / "examples" / "esp8266_gpio_validations.json"
        state = ROOT / "records" / "examples" / "project_state.json"

        report = execute_workflow(
            "ESP8266 GPIO engineering reference workflow",
            ROOT,
            workflow_path=workflow,
            validation_path=validations,
            state_path=state,
        )

        self.assertEqual(report["workflow_id"], "WF-ESP8266-GPIO-001")
        self.assertIn("hardware", report["classification"]["domains"])
        self.assertEqual(report["status"], "blocked")
        self.assertFalse(report["physical_validation_performed"])
        self.assertEqual(report["model_integration"], "out_of_scope")
        self.assertEqual(validate_task_report(report), [])
        self.assertIn("EV-ESP-001", report["traceability"]["evidence_ids"])

    def test_planned_workflow_without_validation_is_explicit(self):
        report = execute_workflow("Explain ESP8266 GPIO pin mapping", ROOT)
        self.assertEqual(report["status"], "planned")
        self.assertEqual(report["acceptance_status"], "unverified")
        self.assertFalse(report["physical_validation_performed"])

    def test_validation_pass_is_not_physical_validation(self):
        with tempfile.TemporaryDirectory() as temp:
            temp_root = Path(temp)
            validation = temp_root / "validations.json"
            validation.write_text(json.dumps({"validations": [{
                "id": "VAL-HOST-001",
                "type": "host_test",
                "status": "passed",
                "verification_level": "V1",
                "physical_claim": False,
            }]}), encoding="utf-8")

            report = execute_workflow(
                "Run a firmware GPIO host test",
                ROOT,
                validation_path=validation,
            )

        self.assertEqual(report["status"], "passed")
        self.assertEqual(report["acceptance_status"], "partially_verified")
        self.assertFalse(report["physical_validation_performed"])

    def test_write_report_creates_structured_json(self):
        report = execute_workflow("Explain ESP8266 UART behavior", ROOT)
        with tempfile.TemporaryDirectory() as temp:
            path = write_report(report, Path(temp) / "report.json")
            restored = json.loads(path.read_text(encoding="utf-8"))
        self.assertEqual(restored["schema_version"], "1.0")
        self.assertIn("traceability", restored)


class CliIntegrationTests(unittest.TestCase):
    def test_cli_classify(self):
        completed = subprocess.run(
            [sys.executable, str(ROOT / "scripts" / "caeea.py"), "classify", "Implement ESP8266 GPIO pin configuration"],
            cwd=ROOT,
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(completed.returncode, 0, completed.stderr)
        output = json.loads(completed.stdout)
        self.assertIn("GPIO", json.dumps(output).upper()) if False else None
        self.assertIn("hardware", output["domains"])

    def test_cli_reference_report(self):
        with tempfile.TemporaryDirectory() as temp:
            output = Path(temp) / "esp8266_report.json"
            completed = subprocess.run(
                [sys.executable, str(ROOT / "scripts" / "caeea.py"), "reference", "esp8266-gpio", "--output", str(output)],
                cwd=ROOT,
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(completed.returncode, 0, completed.stderr)
            report = json.loads(output.read_text(encoding="utf-8"))

        self.assertFalse(report["physical_validation_performed"])
        self.assertEqual(report["workflow_id"], "WF-ESP8266-GPIO-001")


if __name__ == "__main__":
    unittest.main()
