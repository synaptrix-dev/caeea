#!/usr/bin/env python3
"""CAEEA Milestone 03 command-line entry point."""

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from core.env_config import load_local_environment

load_local_environment(ROOT)

from core.context_selector import select_context
from core.report_validator import validate_task_report
from core.task_classifier import classify_task
from core.workflow_engine import execute_workflow, write_report
from core.execution_tools import (
    interpret_host_test,
    interpret_platformio,
    interpret_static_analysis,
    run_command,
    write_execution_result,
)
from core.hardware_intake import (
    confirm_physical_intake,
    create_physical_intake,
    read_hardware_intake,
    write_hardware_intake,
)
from core.model_provider import MockProvider, OpenAIResponsesProvider
from core.model_orchestrator import ModelOrchestrator
from core.specialist_coordinator import SpecialistCoordinator
from core.qa_tools import run_registered_tool
from core.generated_code_verifier import verify_generated_firmware
from core.benchmarking import compare_execution_modes
from core.firmware_generation import generate_and_verify_firmware
from core.context_budget import enforce_context_budget, estimate_context_size
from core.context_selector import select_context_with_budget
from core.specialist_contracts import SPECIALISTS, get_specialist, validate_specialist_request


def print_json(value: dict) -> None:
    print(json.dumps(value, indent=2))


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="caeea", description="Provider-independent CAEEA runtime foundation")
    subparsers = parser.add_subparsers(dest="command", required=True)

    classify = subparsers.add_parser("classify", help="Classify an engineering task")
    classify.add_argument("task", help="Engineering task text")

    context = subparsers.add_parser("context", help="Select relevant local engineering context")
    context.add_argument("task", help="Engineering task text")

    workflow = subparsers.add_parser("workflow", help="Execute a deterministic workflow")
    workflow.add_argument("task", help="Engineering task text")
    workflow.add_argument("--workflow", type=Path, help="Workflow definition JSON")
    workflow.add_argument("--validations", type=Path, help="Build/test/validation JSON input")
    workflow.add_argument("--state", type=Path, help="Project-state JSON input")
    workflow.add_argument("--output", type=Path, help="Write structured report JSON")

    reference = subparsers.add_parser("reference", help="Run a reference engineering workflow")
    reference.add_argument("name", choices=["esp8266-gpio", "esp8266-m05"], help="Reference workflow name")
    reference.add_argument("--output", type=Path, help="Write structured report JSON")

    build = subparsers.add_parser("execute-build", help="Execute a controlled PlatformIO build")
    build.add_argument("--environment", help="PlatformIO environment name")
    build.add_argument("--project", type=Path, default=ROOT, help="PlatformIO project directory")
    build.add_argument("--config", type=Path, help="PlatformIO configuration file")
    build.add_argument("--output", type=Path, help="Write execution result JSON")

    test = subparsers.add_parser("execute-test", help="Execute host-side tests")
    test.add_argument("--test-command", nargs="+", help="Explicit test command")
    test.add_argument("--project", type=Path, default=ROOT, help="Test working directory")
    test.add_argument("--output", type=Path, help="Write execution result JSON")

    static = subparsers.add_parser("execute-static", help="Execute cppcheck static analysis")
    static.add_argument("--path", type=Path, default=ROOT / "core", help="Source path")
    static.add_argument("--output", type=Path, help="Write execution result JSON")

    intake = subparsers.add_parser("physical-intake", help="Create pending human-controlled physical validation")
    intake.add_argument("--board", required=True)
    intake.add_argument("--revision", default="unverified")
    intake.add_argument("--procedure", required=True)
    intake.add_argument("--expected", required=True)
    intake.add_argument("--evidence", nargs="*", default=[])
    intake.add_argument("--output", type=Path, required=True)

    confirm = subparsers.add_parser("physical-confirm", help="Apply human confirmation")
    confirm.add_argument("record", type=Path)
    confirm.add_argument("--confirmed-by", required=True)
    confirm.add_argument("--method", required=True)
    confirm.add_argument("--actual", required=True)
    confirm.add_argument("--outcome", choices=["passed", "failed", "inconclusive"], required=True)
    confirm.add_argument("--evidence", nargs="+", required=True)

    model_plan = subparsers.add_parser("model-plan", help="Plan the least-cost supported reasoning policy")
    model_plan.add_argument("task", help="Engineering task text")

    model_run = subparsers.add_parser("model-run", help="Run a task through the deterministic mock provider")
    model_run.add_argument("task", help="Engineering task text")
    model_run.add_argument("--specialist", choices=sorted(SPECIALISTS), default="system_architect")
    model_run.add_argument("--timeout", type=int, default=30)
    model_run.add_argument("--provider", choices=["mock", "openai"], default="mock")

    orchestrate = subparsers.add_parser("orchestrate", help="Run sequential specialist orchestration")
    orchestrate.add_argument("task", help="Engineering task text")
    orchestrate.add_argument("--provider", choices=["mock", "openai"], default="mock")
    orchestrate.add_argument("--timeout", type=int, default=30)
    orchestrate.add_argument("--max-context-chars", type=int, default=20000)
    orchestrate.add_argument("--validations", type=Path, help="Deterministic validation records JSON")
    orchestrate.add_argument("--state", type=Path, help="Project-state JSON input")
    orchestrate.add_argument("--output", type=Path, help="Write structured report JSON")

    qa_check = subparsers.add_parser("qa-check", help="Run a fixed deterministic engineering check")
    qa_check.add_argument("tool", choices=["host_test", "static_analysis", "firmware_build"])

    verify_generated = subparsers.add_parser("verify-generated", help="Verify candidate firmware in a temporary project copy")
    verify_generated.add_argument("candidate", type=Path, help="JSON object mapping approved relative file paths to source text")
    verify_generated.add_argument("--output", type=Path, help="Write verification report JSON")

    generate_firmware = subparsers.add_parser("generate-firmware", help="Generate a firmware candidate and verify it in a temporary project copy")
    generate_firmware.add_argument("task", help="Firmware task; avoid including secrets or sensitive data")
    generate_firmware.add_argument("--timeout", type=int, default=30)
    generate_firmware.add_argument("--max-context-chars", type=int, default=12000)

    benchmark = subparsers.add_parser("benchmark", help="Compare recorded single/multi-specialist model runs")
    benchmark.add_argument("records", type=Path, help="JSON with single_specialist and multi_specialist run arrays")

    context_budget = subparsers.add_parser("context-budget", help="Estimate and enforce context size")
    context_budget.add_argument("task", help="Engineering task text")
    context_budget.add_argument("--max-chars", type=int, default=20000)

    specialists = subparsers.add_parser("specialists", help="List specialist contracts")
    specialists.add_argument("name", nargs="?", choices=sorted(SPECIALISTS))

    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()

    try:
        if args.command == "classify":
            print_json(classify_task(args.task))
            return 0

        if args.command == "context":
            classification = classify_task(args.task)
            print_json(select_context(classification, ROOT))
            return 0

        if args.command == "model-plan":
            classification = classify_task(args.task)
            orchestrator = ModelOrchestrator(MockProvider(), timeout_seconds=30)
            print_json({"classification": classification, "plan": orchestrator.plan(classification)})
            return 0

        if args.command == "model-run":
            classification = classify_task(args.task)
            selected = select_context(classification, ROOT)
            context_paths = []
            for item in selected["selected"]:
                path = ROOT / item["path"]
                if path.is_file():
                    context_paths.append({**item, "content": path.read_text(encoding="utf-8")})
            provider = MockProvider() if args.provider == "mock" else OpenAIResponsesProvider()
            orchestrator = ModelOrchestrator(provider, timeout_seconds=args.timeout)
            print_json(orchestrator.execute(args.task, context_paths, args.specialist, classification))
            return 0

        if args.command == "orchestrate":
            provider = MockProvider() if args.provider == "mock" else OpenAIResponsesProvider()
            orchestrator = ModelOrchestrator(provider, timeout_seconds=args.timeout)
            coordinator = SpecialistCoordinator(orchestrator, max_context_chars=args.max_context_chars)
            report = execute_workflow(
                task_text=args.task,
                repository_root=ROOT,
                validation_path=args.validations.resolve() if args.validations else None,
                state_path=args.state.resolve() if args.state else None,
                specialist_coordinator=coordinator,
            )
            errors = validate_task_report(report)
            if errors:
                print("Report validation failed:", file=sys.stderr)
                for error in errors:
                    print("- " + error, file=sys.stderr)
                return 2
            if args.output:
                output = args.output.resolve()
                write_report(report, output)
                print(str(output.relative_to(ROOT)) if output.is_relative_to(ROOT) else str(output))
            else:
                print_json(report)
            return 0

        if args.command == "qa-check":
            result = run_registered_tool({"tool": args.tool, "arguments": {}}, ROOT)
            print_json(result)
            return 0 if result["status"] == "passed" else 1

        if args.command == "verify-generated":
            candidate_path = args.candidate.resolve()
            if not candidate_path.is_file():
                raise ValueError("candidate JSON file does not exist")
            if candidate_path.stat().st_size > 1_000_000:
                raise ValueError("candidate JSON exceeds 1 MB input limit")
            with candidate_path.open("r", encoding="utf-8") as handle:
                candidate_files = json.load(handle)
            result = verify_generated_firmware(candidate_files, ROOT)
            if args.output:
                output = args.output.resolve()
                output.parent.mkdir(parents=True, exist_ok=True)
                with output.open("w", encoding="utf-8") as handle:
                    json.dump(result, handle, indent=2)
                    handle.write("\n")
                print(str(output))
            else:
                print_json(result)
            return 0 if result["status"] == "passed" else 1

        if args.command == "benchmark":
            with args.records.resolve().open("r", encoding="utf-8") as handle:
                records = json.load(handle)
            if not isinstance(records, dict):
                raise ValueError("benchmark input must be an object")
            result = compare_execution_modes(
                records.get("single_specialist", []),
                records.get("multi_specialist", []),
            )
            print_json(result)
            return 0

        if args.command == "generate-firmware":
            orchestrator = ModelOrchestrator(
                OpenAIResponsesProvider(),
                timeout_seconds=args.timeout,
                max_retries=0,
            )
            result = generate_and_verify_firmware(
                args.task,
                orchestrator,
                ROOT,
                max_context_chars=args.max_context_chars,
            )
            print_json(result)
            return 0 if result["candidate_verified"] else 1

        if args.command == "context-budget":
            classification = classify_task(args.task)
            print_json(select_context_with_budget(classification, ROOT, args.max_chars))
            return 0

        if args.command == "specialists":
            if args.name:
                print_json({"name": args.name, **get_specialist(args.name)})
            else:
                print_json({name: get_specialist(name) for name in sorted(SPECIALISTS)})
            return 0

        if args.command == "execute-build":
            project = args.project.resolve()
            configs = list(project.glob("platformio*.ini"))
            if args.config:
                selected_config = args.config.resolve()
                if not selected_config.is_file():
                    configs = []
                else:
                    configs = [selected_config]
            if not configs:
                result = {
                    "status": "not-run", "exit_code": None, "command": [], "stdout": "",
                    "stderr": "No platformio*.ini found", "duration_seconds": 0.0,
                    "tool": "platformio", "verification_level": "V1", "physical_claim": False,
                    "warnings": [], "ram_report": None, "flash_report": None,
                }
            else:
                pio = ROOT / ".venv" / "bin" / "platformio"
                command = [str(pio), "run", "-d", str(project)]
                if args.config:
                    command += ["-c", str(args.config.resolve())]
                if args.environment:
                    command += ["-e", args.environment]
                result = interpret_platformio(run_command(command, project))
                version = run_command([str(pio), "--version"], project)
                result["tool_version"] = version["stdout"].strip() or version["stderr"].strip()
            output = args.output.resolve() if args.output else ROOT / "records" / "executions" / "platformio-build.json"
            write_execution_result(result, output)
            print_json(result)
            return 0

        if args.command == "execute-test":
            project = args.project.resolve()
            if args.test_command:
                test_command = args.test_command
            else:
                test_command = [str(ROOT / ".venv" / "bin" / "python"), "-m", "unittest", "discover", "-s", "tests", "-v"]
            result = interpret_host_test(run_command(test_command, project))
            output = args.output.resolve() if args.output else ROOT / "records" / "executions" / "host-tests.json"
            write_execution_result(result, output)
            print_json(result)
            return 0

        if args.command == "execute-static":
            source = args.path.resolve()
            source_files = []
            if source.exists():
                if source.is_dir():
                    source_files = [str(path) for path in source.rglob("*") if path.suffix.lower() in {".c", ".cc", ".cpp", ".h", ".hpp"}]
                elif source.suffix.lower() in {".c", ".cc", ".cpp", ".h", ".hpp"}:
                    source_files = [str(source)]
            if not source.exists():
                result = {"status": "not-run", "exit_code": None, "command": [], "stdout": "", "stderr": f"Source path not found: {source}", "duration_seconds": 0.0, "tool": "cppcheck", "verification_level": "V1", "physical_claim": False, "warnings": []}
            elif not source_files:
                result = {"status": "not-run", "exit_code": None, "command": [], "stdout": "", "stderr": "No C/C++ source files found", "duration_seconds": 0.0, "tool": "cppcheck", "verification_level": "V1", "physical_claim": False, "warnings": []}
            else:
                command = ["cppcheck", "--language=c++", "--std=c++11", "--enable=warning,style,performance,portability", "--error-exitcode=1"] + source_files
                result = interpret_static_analysis(run_command(command, ROOT))
            output = args.output.resolve() if args.output else ROOT / "records" / "executions" / "static-analysis.json"
            write_execution_result(result, output)
            print_json(result)
            return 0

        if args.command == "physical-intake":
            record = create_physical_intake(args.board, args.procedure, args.expected, args.evidence)
            record["board_revision"] = args.revision
            output = args.output.resolve()
            write_hardware_intake(record, output)
            print_json(record)
            return 0

        if args.command == "physical-confirm":
            record = read_hardware_intake(args.record.resolve())
            updated = confirm_physical_intake(record, args.confirmed_by, args.method, args.actual, args.outcome, args.evidence)
            write_hardware_intake(updated, args.record.resolve())
            print_json(updated)
            return 0

        if args.command == "workflow":
            report = execute_workflow(
                task_text=args.task,
                repository_root=ROOT,
                workflow_path=args.workflow.resolve() if args.workflow else None,
                validation_path=args.validations.resolve() if args.validations else None,
                state_path=args.state.resolve() if args.state else None,
            )
        elif args.command == "reference":
            if args.name == "esp8266-m05":
                workflow_path = ROOT / "workflows" / "esp8266_m05.json"
                validations_path = ROOT / "records" / "examples" / "esp8266_m05_validations.json"
                state_path = ROOT / "records" / "examples" / "project_state.json"
                workflow_text = "ESP8266 Milestone 05 end-to-end engineering workflow"
            else:
                workflow_path = ROOT / "workflows" / "esp8266_gpio.json"
                validations_path = ROOT / "records" / "examples" / "esp8266_gpio_validations.json"
                state_path = ROOT / "records" / "examples" / "project_state.json"
                workflow_text = "ESP8266 GPIO engineering reference workflow"
            report = execute_workflow(
                task_text=workflow_text,
                repository_root=ROOT,
                workflow_path=workflow_path,
                validation_path=validations_path,
                state_path=state_path,
            )

        errors = validate_task_report(report)
        if errors:
            print("Report validation failed:", file=sys.stderr)
            for error in errors:
                print("- " + error, file=sys.stderr)
            return 2

        if args.output:
            output = args.output.resolve()
            write_report(report, output)
            print(str(output.relative_to(ROOT)) if output.is_relative_to(ROOT) else str(output))
        else:
            print_json(report)
        return 0

    except (OSError, ValueError, json.JSONDecodeError) as error:
        print("CAEEA error: " + str(error), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
