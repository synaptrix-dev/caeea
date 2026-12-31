"""Validate candidate firmware changes only in a disposable reference-project copy."""

import shutil
import tempfile
import re
from pathlib import Path, PurePosixPath

from .engineering_qa import verify_claim_citations
from .execution_tools import interpret_host_test, interpret_platformio, interpret_static_analysis, run_command


MAX_CANDIDATE_FILES = 32
MAX_CANDIDATE_BYTES = 256_000
ALLOWED_SUFFIXES = {".c", ".cc", ".cpp", ".h", ".hpp"}
ALLOWED_PREFIXES = {"src", "include", "test"}


def validate_candidate_files(files: dict) -> list:
    if not isinstance(files, dict) or not files:
        return ["candidate files must be a non-empty path-to-content object"]
    errors = []
    if len(files) > MAX_CANDIDATE_FILES:
        errors.append("candidate exceeds maximum file count")
    total_bytes = 0
    for name, content in files.items():
        path = PurePosixPath(str(name))
        if path.is_absolute() or ".." in path.parts or not path.parts:
            errors.append("candidate path must be relative and cannot traverse parents: " + str(name))
            continue
        if path.parts[0] not in ALLOWED_PREFIXES:
            errors.append("candidate path is outside approved firmware directories: " + str(name))
        if path.suffix.lower() not in ALLOWED_SUFFIXES:
            errors.append("candidate file extension is not allowed: " + str(name))
        if not isinstance(content, str):
            errors.append("candidate file content must be text: " + str(name))
        else:
            total_bytes += len(content.encode("utf-8"))
    if total_bytes > MAX_CANDIDATE_BYTES:
        errors.append("candidate exceeds maximum total size")
    return errors


def inspect_esp8266_gpio_claims(files: dict) -> dict:
    findings = []
    pattern = re.compile(
        r"(?:GPIO_NUM_(\d+)\b|GPIO\s*[_:= (]+(\d+)\b|k\w*Gpio\s*=\s*(\d+)\b|(?:pinMode|digitalRead|digitalWrite)\s*\(\s*(\d+)\b)",
        re.IGNORECASE,
    )
    for path, content in files.items():
        if not isinstance(content, str):
            continue
        for match in pattern.finditer(content):
            gpio = int(next(value for value in match.groups() if value is not None))
            if 6 <= gpio <= 11:
                findings.append({
                    "path": path,
                    "gpio": gpio,
                    "status": "rejected",
                    "reason": "GPIO6-GPIO11 are flash/SDIO-associated and not approved application GPIOs.",
                })
            elif gpio in {0, 2, 15}:
                findings.append({
                    "path": path,
                    "gpio": gpio,
                    "status": "human_review_required",
                    "reason": "Boot strap constraints and reset-time electrical state require review.",
                })
            elif gpio == 16 and re.search(r"attachInterrupt|interrupt", content, re.IGNORECASE):
                findings.append({
                    "path": path,
                    "gpio": gpio,
                    "status": "rejected",
                    "reason": "GPIO16 does not support the general ESP8266 GPIO interrupt path.",
                })
        if "kOnboardLedGpio" in content:
            findings.append({
                "path": path,
                "gpio": 2,
                "status": "human_review_required",
                "reason": "The symbolic onboard LED pin resolves to GPIO2/D4; confirm boot-safe inactive initialization.",
            })
    rejected = any(item["status"] == "rejected" for item in findings)
    return {
        "status": "rejected" if rejected else "human_review_required" if findings else "passed",
        "findings": findings,
        "evidence_paths": [
            "docs/Knowledge_Base/BOARD_PROFILE.md",
            "docs/Knowledge_Base/GPIO_PIN_MAPPING.md",
            "docs/Knowledge_Base/HARDWARE_CONSTRAINTS.md",
        ],
    }


def verify_generated_firmware(files: dict, repository_root: Path) -> dict:
    errors = validate_candidate_files(files)
    if errors:
        return {"status": "rejected", "accepted": False, "errors": errors, "checks": {}}

    gpio_review = inspect_esp8266_gpio_claims(files)
    if gpio_review["status"] == "rejected":
        return {
            "status": "rejected", "accepted": False,
            "errors": [item["reason"] for item in gpio_review["findings"] if item["status"] == "rejected"],
            "checks": {"gpio_boot_review": gpio_review},
            "staging_only": True,
            "original_project_modified": False,
        }

    repository_root = Path(repository_root).resolve()
    reference_project = repository_root / "reference" / "esp8266-gpio"
    checks = {}
    with tempfile.TemporaryDirectory(prefix="caeea-m09-") as temporary_directory:
        staging_root = Path(temporary_directory)
        staged_project = staging_root / "esp8266-gpio"
        shutil.copytree(
            reference_project,
            staged_project,
            ignore=shutil.ignore_patterns(".pio", ".git", "__pycache__"),
        )
        for name, content in files.items():
            destination = staged_project.joinpath(*PurePosixPath(name).parts)
            destination.parent.mkdir(parents=True, exist_ok=True)
            destination.write_text(content, encoding="utf-8")

        clang_format = shutil.which("clang-format")
        if clang_format:
            format_targets = [str(staged_project / name) for name in sorted(files)]
            result = run_command([clang_format, "--dry-run", "--Werror", *format_targets], repository_root)
            checks["format"] = {**result, "tool": "clang-format"}
        else:
            checks["format"] = {
                "status": "not-run", "tool": "clang-format", "exit_code": None,
                "stderr": "clang-format is not installed", "command": [],
            }

        cppcheck = shutil.which("cppcheck")
        source_files = [str(staged_project / name) for name in sorted(files) if Path(name).suffix.lower() in ALLOWED_SUFFIXES]
        if cppcheck and source_files:
            result = run_command([
                cppcheck, "--language=c++", "--std=c++11",
                "--enable=warning,style,performance,portability", "--error-exitcode=1",
                *source_files,
            ], repository_root)
            checks["static_analysis"] = {**interpret_static_analysis(result), "command": result["command"]}
        else:
            checks["static_analysis"] = {
                "status": "not-run", "tool": "cppcheck", "exit_code": None,
                "stderr": "cppcheck or candidate source unavailable", "command": [],
            }

        pio = repository_root / ".venv" / "bin" / "platformio"
        pio_executable = str(pio) if pio.is_file() else (shutil.which("platformio") or "platformio")
        build_result = run_command(
            [pio_executable, "run", "-d", str(staged_project), "-e", "nodemcuv2"],
            repository_root,
        )
        checks["firmware_build"] = interpret_platformio(build_result)

        host_source = staged_project / "test" / "led_policy_test.cpp"
        if host_source.is_file() and shutil.which("g++"):
            host_binary = staging_root / "led-policy-test"
            host_result = run_command([
                "g++", "-std=c++11", "-Wall", "-Wextra", "-Werror",
                "-I" + str(staged_project / "include"),
                str(host_source), "-o", str(host_binary),
            ], repository_root)
            if host_result["status"] == "passed":
                run_result = run_command([str(host_binary)], repository_root)
                host_result["run"] = run_result
                if run_result["status"] != "passed":
                    host_result["status"] = run_result["status"]
            checks["host_test"] = interpret_host_test(host_result)
        else:
            checks["host_test"] = {
                "status": "not-run", "tool": "host_test", "exit_code": None,
                "stderr": "g++ or reference host test unavailable", "command": [],
                "verification_level": "V1", "physical_claim": False,
            }

    required_checks = ("format", "static_analysis", "firmware_build", "host_test")
    checks["gpio_boot_review"] = gpio_review
    checks["knowledge_citations"] = verify_claim_citations([
        {"claim": "Candidate GPIO use follows documented ESP8266 board and boot constraints.", "citations": gpio_review["evidence_paths"]},
    ], repository_root)
    passed = all(checks.get(name, {}).get("status") == "passed" for name in required_checks)
    passed = passed and gpio_review["status"] == "passed"
    passed = passed and checks["knowledge_citations"]["status"] == "passed"
    return {
        "status": "passed" if passed else "inconclusive",
        "accepted": False,
        "engineering_acceptance": "pending_human_review" if passed else "not_accepted",
        "reason": "Checks ran against a temporary project copy; human engineering and traceability review is still required.",
        "checks": checks,
        "candidate_files": sorted(files),
        "staging_only": True,
        "original_project_modified": False,
    }
