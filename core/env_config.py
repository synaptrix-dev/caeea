"""Load local developer environment settings without overriding the shell."""

from pathlib import Path

from dotenv import load_dotenv


def load_local_environment(project_root: Path) -> bool:
    return load_dotenv(Path(project_root) / ".env", override=False)