"""Read user defaults from a JSON configuration file."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any


def load_config(config_path: Path | None = None) -> dict[str, Any]:
    """Read defaults from the given path or ~/.fixit.json, if present."""

    if config_path is not None:
        path = config_path
    else:
        path = Path.home() / ".fixit.json"

    try:
        text = path.read_text(encoding="utf-8")
    except FileNotFoundError:
        return {}
    except UnicodeDecodeError as exc:
        raise ValueError(f"Config file '{path}' must use UTF-8") from exc
    except OSError as exc:
        raise ValueError(f"Cannot read config file '{path}': {exc}") from exc

    try:
        config = json.loads(text)
    except json.JSONDecodeError as exc:
        raise ValueError(
            f"Invalid JSON in '{path}' at line {exc.lineno}, column {exc.colno}: "
            f"{exc.msg}"
        ) from exc

    if not isinstance(config, dict):
        raise TypeError(f"Config file '{path}' must contain a JSON object")

    password = config.get("password", {})
    if not isinstance(password, dict):
        raise TypeError(
            f"Config file '{path}' must contain a JSON object for 'password'"
        )

    if "length" in password:
        length = password["length"]
        # Python treats booleans as integers, but JSON true and false are flags.
        if isinstance(length, bool) or not isinstance(length, int):
            raise TypeError(
                f"Config file '{path}': 'password.length' must be an integer"
            )
        if length <= 0:
            raise ValueError(
                f"Config file '{path}': 'password.length' must be positive"
            )

    return config
