import json
import tempfile
import unittest
from pathlib import Path

import sys

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from core.task_classifier import classify_task
from core.context_selector import select_context
from core.validation_processor import process_validation
from core.project_state import update_project_state
from core.record_validator import validate_record


class TaskClassifierTests(unittest.TestCase):
    def test_firmware_gpio_task(self):
        result = classify_task("Implement and build an ESP8266 GPIO driver")
        self.assertIn("firmware", result["domains"])
        self.assertIn("hardware", result["domains"])
        self.assertEqual(result["risk"], "R2")
        self.assertIn("build", result["validation_requirements"])

    def test_lookup_task_stays_low_complexity(self):
        result = classify_task("Explain ESP8266 UART transfer limitations")
        self.assertEqual(result["complexity"], "L0")

    def test_unknown_board_escalates_risk(self):
        result = classify_task("Debug an unknown board power supply before testing")
        self.assertEqual(result["risk"], "R3")
        self.assertEqual(result["complexity"], "L3")


class ContextSelectorTests(unittest.TestCase):
    def test_relevant_context_selected(self):
        task = classify_task("Implement ESP8266 GPIO pin configuration")
        result = select_context(task, ROOT)
        paths = {item["path"] for item in result["selected"]}
        self.assertIn("docs/Knowledge_Base/GPIO_PIN_MAPPING.md", paths)
        self.assertIn("VALIDATION.md", paths)
        self.assertIn("docs/Knowledge_Base/BOARD_PROFILE.md", paths)

    def test_missing_document_is_reported(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "knowledge").mkdir()
            (root / "knowledge" / "context_manifest.json").write_text(json.dumps({
                "documents": [{"path": "missing.md", "tags": ["hardware"]}]
            }), encoding="utf-8")
            result = select_context({"domains": ["hardware"], "hardware_knowledge_required": True}, root)
        self.assertEqual(result["selected"], [])
        self.assertEqual(result["missing"], ["missing.md"])


class ValidationProcessorTests(unittest.TestCase):
    def test_build_result_is_v1_not_physical(self):
        result = process_validation({
            "id": "VAL-001", "type": "build", "status": "passed",
            "verification_level": "V1", "physical_claim": False
        })
        self.assertEqual(result["verification_level"], "V1")

    def test_physical_claim_requires_v3(self):
        with self.assertRaises(ValueError):
            process_validation({
                "id": "VAL-002", "type": "physical_validation", "status": "passed",
                "verification_level": "V1", "physical_claim": True
            })

    def test_invalid_status_rejected(self):
        with self.assertRaises(ValueError):
            process_validation({
                "id": "VAL-003", "type": "build", "status": "okay",
                "verification_level": "V1"
            })


class RecordValidatorTests(unittest.TestCase):
    def test_c1_requires_actual_board(self):
        errors = validate_record("evidence", {
            "id": "EV-001", "claim": "Tested", "class": "C1", "source": "board test"
        })
        self.assertTrue(any("actual_board" in error for error in errors))

    def test_invalid_requirement_status(self):
        errors = validate_record("requirement", {
            "id": "REQ-001", "title": "A requirement", "status": "unknown", "verification": []
        })
        self.assertTrue(any("invalid status" in error for error in errors))


class ProjectStateTests(unittest.TestCase):
    def test_merge_preserves_existing_and_adds_defects(self):
        state = {"known_defects": ["A"], "unresolved_issues": [], "validated_requirements": [], "validation_runs": []}
        updated = update_project_state(state, {
            "defects": ["A", "B"],
            "unresolved_issues": ["missing firmware"],
            "validations": [{"id": "VAL-001", "status": "passed", "requirement_ids": ["REQ-001"]}],
        })
        self.assertEqual(updated["known_defects"], ["A", "B"])
        self.assertEqual(updated["unresolved_issues"], ["missing firmware"])
        self.assertIn("REQ-001", updated["validated_requirements"])


if __name__ == "__main__":
    unittest.main()
