import json


def json_get(raw: str, path: str) -> object:
    try:
        current = json.loads(raw)
    except json.JSONDecodeError:
        raise ValueError("Invalid JSON") from None

    try:
        for key in path.split("."):
            if isinstance(current, dict):
                current = current[key]

            elif isinstance(current, list):
                current = current[int(key)]

            else:
                raise TypeError("Cannot traverse a scalar value")

    except (KeyError, IndexError, ValueError, TypeError):
        raise ValueError("Path not found") from None

    return current