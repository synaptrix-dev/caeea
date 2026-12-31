"""Path-resolution and staged-directory safety helpers for M10."""

from pathlib import Path, PurePosixPath


def resolve_inside(root: Path, relative_path: str) -> Path:
    root = Path(root).resolve()
    relative = PurePosixPath(relative_path)
    if relative.is_absolute() or ".." in relative.parts:
        raise ValueError("path must be relative and cannot traverse parents")
    target = root.joinpath(*relative.parts)
    try:
        resolved = target.resolve(strict=False)
        resolved.relative_to(root)
    except (ValueError, RuntimeError) as error:
        raise ValueError("path resolves outside the staging root") from error
    return resolved


def reject_symlink_ancestors(root: Path, relative_path: str) -> list:
    root = Path(root).resolve()
    relative = PurePosixPath(relative_path)
    errors = []
    current = root
    for part in relative.parts:
        current = current / part
        if current.is_symlink():
            errors.append("symlink is not permitted in candidate path: " + str(relative))
            break
    return errors


def find_staged_symlinks(root: Path) -> list:
    root = Path(root).resolve()
    if not root.is_dir():
        return []
    return [str(path.relative_to(root)) for path in root.rglob("*") if path.is_symlink()]
