"""fixit - a tiny Python CLI toolbox made for practicing open source contributions."""

import importlib.metadata


def _read_version() -> str:
    """Return the installed fixit version.

    The version is defined only in ``pyproject.toml``; it is read back from the
    installed package metadata. When fixit is imported from a source checkout
    that was never installed, ``0.0.0`` is used as a safe fallback.
    """
    try:
        return importlib.metadata.version("fixit")
    except importlib.metadata.PackageNotFoundError:
        return "0.0.0"


__version__ = _read_version()
