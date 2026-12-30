"""Controlled local engineering command execution and result interpretation."""

import re
import shutil
import subprocess
import time
from pathlib import Path


def run_command(command: list, cwd: Path, timeout_seconds: int = 300) -> dict:
    if not isinstance(command, list) or not command:
        raise ValueError("command must be a non-empty list")
    executable = shutil.which(command[0])
    if executable is None:
        return {
            "status": "not-run",
            "exit_code": None,
            "command": command,
            "stdout": "",
            "stderr": f"Executable not found: {command[0]}",
            "duration_seconds": 0.0,
        }

    resolved = [executable] + command[1:]
    started = time.monotonic()
    try:
        completed = subprocess.run(
            resolved,
            cwd=str(cwd),
            capture_output=True,
            text=True,
            timeout=timeout_seconds,
            check=False,
            shell=False,
        )
        status = "passed" if completed.returncode == 0 else "failed"
        stdout = completed.stdout
        stderr = completed.stderr
        exit_code = completed.returncode
    except subprocess.TimeoutExpired as error:
        stdout = error.stdout.decode() if isinstance(error.stdout, bytes) else (error.stdout or "")
        stderr = error.stderr.decode() if isinstance(error.stderr, bytes) else (error.stderr or "")
        stderr = (stderr or "") + f"\nExecution timed out after {timeout_seconds} seconds"
        exit_code = None
        status = "inconclusive"

    return {
        "status": status,
        "exit_code": exit_code,
        "command": resolved,
        "stdout": stdout,
        "stderr": stderr,
        "duration_seconds": round(time.monotonic() - started, 3),
    }


def parse_memory_report(output: str) -> dict:
    ram_match = re.search(r"RAM:\s*\[.*?\]\s*([0-9]+(?:,[0-9]+)*(?:\.[0-9]+)?%[^\n]*)", output, re.I)
    flash_match = re.search(r"Flash:\s*\[.*?\]\s*([0-9]+(?:,[0-9]+)*(?:\.[0-9]+)?%[^\n]*)", output, re.I)
    return {
        "ram_report": ram_match.group(1).strip() if ram_match else None,
        "flash_report": flash_match.group(1).strip() if flash_match else None,
    }


def interpret_platformio(result: dict) -> dict:
    output = result["stdout"] + "\n" + result["stderr"]
    interpreted = dict(result)
    interpreted.update(parse_memory_report(output))
    interpreted["tool"] = "platformio"
    interpreted["verification_level"] = "V1"
    interpreted["physical_claim"] = False
    interpreted["warnings"] = re.findall(r"warning[:\s].*", output, re.I)
    return interpreted


def interpret_host_test(result: dict) -> dict:
    interpreted = dict(result)
    interpreted["tool"] = "host_test"
    interpreted["verification_level"] = "V1"
    interpreted["physical_claim"] = False
    interpreted["warnings"] = []
    return interpreted


def interpret_static_analysis(result: dict) -> dict:
    output = result["stdout"] + "\n" + result["stderr"]
    interpreted = dict(result)
    interpreted["tool"] = "cppcheck"
    interpreted["verification_level"] = "V1"
    interpreted["physical_claim"] = False
    interpreted["warnings"] = re.findall(r"\[.*?\]:.*", output)
    return interpreted


def write_execution_result(result: dict, output_path: Path) -> Path:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(__import__("json").dumps(result, indent=2) + "\n", encoding="utf-8")
    return output_path
