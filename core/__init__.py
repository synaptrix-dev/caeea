"""Deterministic, provider-independent CAEEA core components."""

from .task_classifier import classify_task
from .context_selector import select_context
from .validation_processor import process_validation
from .project_state import update_project_state
from .workflow_engine import execute_workflow, write_report
from .report_validator import validate_task_report
from .execution_tools import run_command, interpret_platformio, interpret_host_test, interpret_static_analysis
from .hardware_intake import create_physical_intake, confirm_physical_intake

__all__ = [
    "classify_task",
    "select_context",
    "process_validation",
    "update_project_state",
    "execute_workflow",
    "write_report",
    "validate_task_report",
    "run_command",
    "interpret_platformio",
    "interpret_host_test",
    "interpret_static_analysis",
    "create_physical_intake",
    "confirm_physical_intake",
]
