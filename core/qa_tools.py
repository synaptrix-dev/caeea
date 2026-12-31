"""Fixed-argument registry for deterministic local engineering checks."""

import sys
from pathlib import Path

from .execution_tools import interpret_host_test, interpret_platformio, interpret_static_analysis, run_command
from .security_controls import validate_registered_tool_request


def run_registered_tool(request: dict, repository_root: Path) -> dict:
    errors = validate_registered_tool_request(request)
    if errors:
        raise ValueError("; ".join(errors))

    root = Path(repository_root).resolve()
    tool = request["tool"]
    if tool == "host_test":
        command = [sys.executable, "-m", "unittest", "discover", "-s", "tests", "-v"]
        return interpret_host_test(run_command(command, root))

    project = root / "reference" / "esp8266-gpio"
    if tool == "static_analysis":
        source_files = sorted(
            str(path) for path in project.rglob("*")
            if path.suffix.lower() in {".c", ".cc", ".cpp", ".h", ".hpp"}
        )
        if not source_files:
            return {
                "status": "not-run", "exit_code": None, "command": [], "stdout": "",
                "stderr": "No reference C/C++ source files found", "duration_seconds": 0.0,
                "tool": "cppcheck", "verification_level": "V1", "physical_claim": False,
                "warnings": [],
            }
        command = [
            "cppcheck", "--language=c++", "--std=c++11",
            "--enable=warning,style,performance,portability", "--error-exitcode=1",
            *source_files,
        ]
        return interpret_static_analysis(run_command(command, root))

    platformio = root / ".venv" / "bin" / "platformio"
    executable = str(platformio) if platformio.is_file() else "platformio"
    command = [executable, "run", "-d", str(project), "-e", "nodemcuv2"]
    return interpret_platformio(run_command(command, root))