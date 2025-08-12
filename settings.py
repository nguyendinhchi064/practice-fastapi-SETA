import os
from typing import Optional
from dotenv import load_dotenv

load_dotenv()


def get_config(key: str, default: Optional[str] = None) -> str:
    """Read an env var as a string, falling back to default."""
    return os.getenv(key, default)


def get_config_int(key: str, default: int) -> int:
    """Read an env var as an int, falling back to default if missing/invalid."""
    raw = os.getenv(key)
    try:
        return int(raw) if raw is not None else default
    except ValueError:
        return default


# --- Defaults (override via .env or real env) ---
POSTGRES_USER: str = get_config("POSTGRES_USER", "todo")
POSTGRES_PASSWORD: str = get_config("POSTGRES_PASSWORD", "secret")
POSTGRES_DB: str = get_config("POSTGRES_DB", "todos")

