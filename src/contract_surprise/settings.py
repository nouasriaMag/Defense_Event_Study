"""Read private settings from the environment or the git-ignored .env file."""
import os
from pathlib import Path


def setting(name, hint=""):
    if os.environ.get(name):
        return os.environ[name]
    env = Path(".env")
    for line in env.read_text().splitlines() if env.exists() else []:
        key, _, value = line.partition("=")
        if key.strip() == name and value.strip():
            return value.strip().strip('"')
    raise SystemExit(f"{name} is not set. {hint}")
