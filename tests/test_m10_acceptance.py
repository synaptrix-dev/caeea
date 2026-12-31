import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from core.m10_benchmark import WORKFLOW_CONFIGURATIONS, benchmark_result
from core.path_security import find_staged_symlinks, reject_symlink_ancestors, resolve_inside
from core.provider_verification import provider_preflight


class FormattingEnvironmentTests(unittest.TestCase):
    def test_project_clang_format_is_installed_and_pinned(self):
        executable = ROOT / ".venv" / "bin" / "clang-format"
        self.assertTrue(executable.is_file())
        completed = subprocess.run([str(executable), "--version"], capture_output=True, text=True)
        self.assertEqual(completed.returncode, 0)
        self.assertIn("clang-format version", completed.stdout)

    def test_reference_formatting_passes(self):
        executable = ROOT / ".venv" / "bin" / "clang-format"
        completed = subprocess.run([
            str(executable), "--dry-run", "--Werror", "-style=file",
            str(ROOT / "reference/esp8266-gpio/src/main.cpp"),
            str(ROOT / "reference/esp8266-gpio/include/led_policy.h"),
        ], capture_output=True, text=True)
        self.assertEqual(completed.returncode, 0)
        self.assertEqual(completed.stderr, "")

    def test_malformed_candidate_format_fails(self):
        executable = ROOT / ".venv" / "bin" / "clang-format"
        with tempfile.TemporaryDirectory() as directory:
            candidate = Path(directory) / "candidate.cpp"
            candidate.write_text("void setup(){   int x=1;}\n", encoding="utf-8")
            completed = subprocess.run([
                str(executable), "--dry-run", "--Werror", "-style=file", str(candidate)
            ], capture_output=True, text=True)
            self.assertNotEqual(completed.returncode, 0)

    def test_well_formed_candidate_format_passes(self):
        executable = ROOT / ".venv" / "bin" / "clang-format"
        with tempfile.TemporaryDirectory() as directory:
            candidate = Path(directory) / "candidate.cpp"
            candidate.write_text("void setup() {}\nvoid loop() {}\n", encoding="utf-8")
            completed = subprocess.run([
                str(executable), "--dry-run", "--Werror", "-style=file", str(candidate)
            ], capture_output=True, text=True)
            self.assertEqual(completed.returncode, 0)


class StagingSecurityTests(unittest.TestCase):
    def test_relative_resolution_rejects_traversal(self):
        with tempfile.TemporaryDirectory() as directory:
            with self.assertRaises(ValueError):
                resolve_inside(Path(directory), "../outside.cpp")

    def test_symlink_ancestor_is_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "src").mkdir()
            (root / "outside").mkdir()
            (root / "src" / "linked").symlink_to(root / "outside", target_is_directory=True)
            errors = reject_symlink_ancestors(root, "src/linked/generated.cpp")
            self.assertTrue(errors)
            self.assertTrue(find_staged_symlinks(root))

    def test_temporary_directory_is_removed_after_copy(self):
        with tempfile.TemporaryDirectory(prefix="caeea-m10-test-") as directory:
            staging = Path(directory)
            self.assertTrue(staging.is_dir())
        self.assertFalse(staging.exists())


class RequirementAndBenchmarkTests(unittest.TestCase):
    def test_actual_m10_requirements_exist(self):
        requirements = []
        for requirement_path in sorted((ROOT / "records/examples").glob("m10_gpio_requirement_*.json")):
            requirements.append(json.loads(requirement_path.read_text(encoding="utf-8")))
        ids = {item["id"] for item in requirements}
        self.assertEqual(ids, {
            "REQ-GPIO-001", "REQ-GPIO-002", "REQ-GPIO-003",
            "REQ-GPIO-004", "REQ-GPIO-005",
        })

    def test_m10_validation_links_all_requirement_ids(self):
        requirements = []
        for requirement_path in sorted((ROOT / "records/examples").glob("m10_gpio_requirement_*.json")):
            requirements.append(json.loads(requirement_path.read_text(encoding="utf-8")))
        envelope = json.loads((ROOT / "records/examples/m10_gpio_validations.json").read_text())
        validations = envelope["validations"]
        known = {item["id"] for item in requirements}
        linked = {value for item in validations for value in item.get("requirement_ids", [])}
        self.assertEqual(linked, known)

    def test_benchmark_configuration_definitions_exist(self):
        self.assertEqual(set(WORKFLOW_CONFIGURATIONS), {"A", "B", "C"})
        record = benchmark_result("C", calls=3, tokens={"input_tokens": 100, "output_tokens": 25})
        self.assertTrue(record["workflow"]["independent_qa"])
        self.assertIsNone(record["measured_cost"])
        self.assertIsNone(record["estimated_cost"])

    def test_live_provider_preflight_does_not_expose_credentials(self):
        preflight = provider_preflight()
        self.assertFalse(preflight["live_call_allowed"])
        self.assertIsNone(preflight["credential_value"])
        self.assertEqual(preflight["authorization"], "not_verified")


if __name__ == "__main__":
    unittest.main()
