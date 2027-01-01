#!/usr/bin/env python3
"""Compile and run the reference LED policy host test."""

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main() -> int:
    project = ROOT / "reference" / "esp8266-gpio"
    source = project / "test" / "led_policy_test.cpp"
    output = Path("/tmp/caeea_led_policy_test")

    compile_result = subprocess.run([
        "g++", "-std=c++11", "-Wall", "-Wextra", "-Werror",
        "-I" + str(project / "include"),
        str(source), "-o", str(output),
    ], cwd=ROOT, capture_output=True, text=True)

    if compile_result.stdout:
        print(compile_result.stdout, end="")
    if compile_result.stderr:
        print(compile_result.stderr, end="", file=sys.stderr)
    if compile_result.returncode != 0:
        return compile_result.returncode

    run_result = subprocess.run([str(output)], cwd=ROOT, capture_output=True, text=True)
    if run_result.stdout:
        print(run_result.stdout, end="")
    if run_result.stderr:
        print(run_result.stderr, end="", file=sys.stderr)
    return run_result.returncode


if __name__ == "__main__":
    raise SystemExit(main())
