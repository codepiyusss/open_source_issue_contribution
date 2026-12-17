"""Installation checks for the `fixit doctor` command."""

import platform
import shutil
from pathlib import Path
from typing import Callable, Dict, List, Optional

import fixit

MODULE_COMMAND = "python -m fixit"


def check_installation(
    which: Optional[Callable[[str], Optional[str]]] = None,
) -> Dict[str, object]:
    """Return diagnostic data about the running fixit installation.

    Example:
        info = check_installation()
        print(info["python_version"])
    """
    finder = shutil.which if which is None else which
    command_path = finder("fixit")
    return {
        "python_version": platform.python_version(),
        "package_path": Path(fixit.__file__).resolve().parent,
        "command_path": command_path,
        "on_path": command_path is not None,
        "hint": None if command_path else MODULE_COMMAND,
    }


def format_installation(info: Dict[str, object]) -> List[str]:
    """Return short, friendly lines describing an installation check."""
    lines = [
        f"Python {info['python_version']}",
        f"fixit package: {info['package_path']}",
    ]
    if info["command_path"] is None:
        lines.append("fixit command: not found on PATH")
        lines.append(f"try: {info['hint']}")
    else:
        lines.append(f"fixit command: {info['command_path']}")
    return lines
