"""Context budgeting and duplicate-context elimination."""

import hashlib


def estimate_context_size(context_items: list) -> dict:
    unique = {}
    duplicates = []
    total_chars = 0

    for item in context_items:
        if not isinstance(item, dict):
            raise ValueError("context item must be a mapping")
        identity = item.get("path") or item.get("content") or repr(item)
        text = item.get("content", "")
        digest = hashlib.sha256((identity + "\n" + str(text)).encode("utf-8")).hexdigest()
        if digest in unique:
            duplicates.append(identity)
            continue
        unique[digest] = item
        total_chars += len(identity) + len(str(text))

    return {
        "item_count": len(unique),
        "duplicate_count": len(duplicates),
        "estimated_chars": total_chars,
        "estimated_tokens_rough": (total_chars + 3) // 4,
    }


def enforce_context_budget(context_items: list, max_chars: int) -> dict:
    if max_chars <= 0:
        raise ValueError("max_chars must be positive")

    selected = []
    deferred = []
    current_chars = 0
    seen = set()

    for item in context_items:
        identity = item.get("path") or item.get("content") or repr(item)
        digest = hashlib.sha256(identity.encode("utf-8")).hexdigest()
        if digest in seen:
            continue
        seen.add(digest)
        size = len(identity) + len(str(item.get("content", "")))
        if current_chars + size <= max_chars:
            selected.append(item)
            current_chars += size
        else:
            deferred.append(identity)

    return {
        "selected": selected,
        "deferred": deferred,
        "estimated_chars": current_chars,
        "max_chars": max_chars,
    }
