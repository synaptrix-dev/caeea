"""Small metadata-based context selector. No vector database or network access."""

import json
from pathlib import Path


def load_manifest(repository_root: Path) -> dict:
    manifest_path = repository_root / "knowledge" / "context_manifest.json"
    if not manifest_path.is_file():
        raise FileNotFoundError(f"context manifest missing: {manifest_path}")
    with manifest_path.open("r", encoding="utf-8") as handle:
        manifest = json.load(handle)
    if not isinstance(manifest, dict) or not isinstance(manifest.get("documents"), list):
        raise ValueError("invalid context manifest")
    return manifest


def select_context(task: dict, repository_root: Path) -> dict:
    if not isinstance(task, dict):
        raise ValueError("task must be a mapping")
    domains = set(task.get("domains", []))
    hardware_required = task.get("hardware_knowledge_required", False)

    manifest = load_manifest(repository_root)
    selected = []
    missing = []

    for document in manifest["documents"]:
        tags = set(document.get("tags", []))
        if hardware_required:
            overlap = domains & tags
        else:
            overlap = domains & tags

        always_include = document.get("always_include", False)
        if always_include or overlap:
            path_text = document["path"]
            path = repository_root / path_text
            item = {
                "path": path_text,
                "reason": "always included" if always_include else "domain/tag match: " + ", ".join(sorted(overlap)),
                "evidence_scope": document.get("evidence_scope", "C5"),
            }
            if path.is_file():
                selected.append(item)
            else:
                missing.append(path_text)

    return {"selected": selected, "missing": missing}


def select_context_with_budget(task: dict, repository_root: Path, max_chars: int) -> dict:
    from .context_budget import enforce_context_budget, estimate_context_size

    selected = select_context(task, repository_root)
    items = []
    for item in selected["selected"]:
        path = repository_root / item["path"]
        content = path.read_text(encoding="utf-8") if path.is_file() else ""
        items.append({**item, "content": content})

    estimate = estimate_context_size(items)
    budget = enforce_context_budget(items, max_chars)
    return {
        "selected": [
            {key: value for key, value in item.items() if key != "content"}
            for item in budget["selected"]
        ],
        "missing": selected["missing"],
        "deferred": budget["deferred"],
        "estimate": estimate,
        "budget": {"estimated_chars": budget["estimated_chars"], "max_chars": max_chars},
    }
