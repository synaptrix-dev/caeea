"""Deterministic, provider-independent CAEEA core components."""

from .task_classifier import classify_task
from .context_selector import select_context
from .validation_processor import process_validation
from .project_state import update_project_state

__all__ = [
    "classify_task",
    "select_context",
    "process_validation",
    "update_project_state",
]
