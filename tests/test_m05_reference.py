import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from core.workflow_engine import execute_workflow


class ReferenceProjectTests(unittest.TestCase):
    def test_reference_files_exist(self):
        project = ROOT / "reference" / "esp8266-gpio"
        self.assertTrue((project / "platformio.ini").is_file())
        self.assertTrue((project / "src" / "main.cpp").is_file())
        self.assertTrue((project / "include" / "led_policy.h").is_file())
        self.assertTrue((project / "test" / "led_policy_test.cpp").is_file())

    def test_host_policy_test_passes(self):
        completed = subprocess.run(
            [sys.executable, str(ROOT / "scripts" / "run_reference_host_test.py")],
            cwd=ROOT,
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(completed.returncode, 0, completed.stderr)

    def test_m05_workflow_is_blocked_without_hardware(self):
        report = execute_workflow(
            "ESP8266 Milestone 05 end-to-end engineering workflow",
            ROOT,
            workflow_path=ROOT / "workflows" / "esp8266_m05.json",
            validation_path=ROOT / "records" / "examples" / "esp8266_m05_validations.json",
            state_path=ROOT / "records" / "examples" / "project_state.json",
        )
        self.assertEqual(report["workflow_id"], "WF-ESP8266-M05-001")
        self.assertFalse(report["physical_validation_performed"])
        self.assertEqual(report["status"], "blocked")
        self.assertEqual(report["acceptance_status"], "blocked")

    def test_cli_m05_report(self):
        completed = subprocess.run(
            [sys.executable, str(ROOT / "scripts" / "caeea.py"), "reference", "esp8266-m05", "--output", "/tmp/caeea-m05-report.json"],
            cwd=ROOT,
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(completed.returncode, 0, completed.stderr)
        report = json.loads(Path("/tmp/caeea-m05-report.json").read_text(encoding="utf-8"))
        self.assertFalse(report["physical_validation_performed"])
        self.assertIn("EV-M05-BUILD-001", report["traceability"]["evidence_ids"])


if __name__ == "__main__":
    unittest.main()
