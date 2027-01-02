"""Scaffold the files for a new fixit command."""

import argparse
import re
import sys
from pathlib import Path


def _valid_name(name: str) -> bool:
    return bool(re.fullmatch(r"[a-z][a-z0-9_]*", name))


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(
        description="Create the module and test stubs for a new fixit command."
    )
    parser.add_argument("name", help="command name (lowercase letters, digits, underscores)")
    args = parser.parse_args(argv)

    if not _valid_name(args.name):
        print(
            "Error: command name must start with a letter and contain only "
            "lowercase letters, digits and underscores.",
            file=sys.stderr,
        )
        return 2

    root = Path(__file__).resolve().parent.parent
    module_path = root / "fixit" / f"{args.name}.py"
    test_path = root / "tests" / f"test_{args.name}.py"

    if module_path.exists() or test_path.exists():
        print(
            f"Error: files already exist for '{args.name}'; refusing to overwrite.",
            file=sys.stderr,
        )
        return 1

    module_content = (
        f'"""Implementation of the {args.name} command."""\n\n\n'
        f"def {args.name}(value):\n"
        f'    """Return the result for the {args.name} command.\n\n'
        f"    Replace this skeleton with the real implementation.\n"
        f'    """\n'
        f"    return value\n"
    )
    test_content = (
        f'"""Tests for the {args.name} command."""\n\n'
        f"from fixit.{args.name} import {args.name}\n\n\n"
        f"def test_{args.name}_basic():\n"
        f'    """The scaffolded function returns its input unchanged."""\n'
        f"    assert {args.name}(\"example\") == \"example\"\n"
    )

    module_path.write_text(module_content, encoding="utf-8")
    test_path.write_text(test_content, encoding="utf-8")

    print("Created:")
    print(f"  {module_path.relative_to(root)}")
    print(f"  {test_path.relative_to(root)}")
    print()
    print("Add these lines to fixit/cli.py:")
    print(f"  from fixit import {args.name}")
    print(f"  def run_{args.name}(args): ...")
    print(f"  # register the '{args.name}' subparser and dispatch entry")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
