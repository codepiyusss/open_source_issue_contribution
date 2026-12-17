# How It Works

What happens when you type a command like `fixit palindrome level`? This
page follows that one command from your terminal through the code and
back, so you know where to make changes.

## The journey of `fixit palindrome level`

1. **Your terminal starts the tool.** The `fixit` command (from the
   `fixit = "fixit.cli:main"` entry point in `pyproject.toml`) — or
   `python -m fixit`, which calls the same place from
   `fixit/__main__.py` — hands control to `main()` in `fixit/cli.py`.
2. **`main()` builds the parser and reads your words.** It calls
   `build_parser()`, which defines every command the tool accepts, then
   `parser.parse_args(...)` turns `palindrome level` into values:
   the command is `palindrome`, and its `text` argument is `level`.
3. **The command is looked up and run.** `main()` finds the command
   name in `COMMAND_TABLE` and calls the matching runner function —
   for `palindrome`, that is `run_palindrome(args)` in `fixit/cli.py`.
4. **The runner does the printing.** `run_palindrome` passes the text
   to `textutils.is_palindrome(...)` (in `fixit/textutils.py`), which
   keeps only letters and numbers, lowercases them, and checks whether
   they read the same forwards and backwards. The runner prints the
   result (`True` for `level`), and `main()` returns `0` (success).

So the work is split in two: small functions in `fixit/<module>.py`
files do the actual thinking and return values, while `fixit/cli.py`
handles arguments, calls those functions, and prints answers.

## Where a new command would be added

Following the `palindrome` pattern, a new command needs four small
pieces, all in or near `fixit/cli.py`:

1. **The logic** — a function in the matching `fixit/` module (for
   example `fixit/textutils.py`), with a docstring showing an example.
2. **A runner** — a `run_<name>(args)` function in `fixit/cli.py` that
   calls your function and prints the result.
3. **Argument definitions** — a `sub.add_parser("<name>", ...)` block
   in `build_parser()` declaring the command's arguments. This is also
   what powers `fixit <name> --help`.
4. **The dispatch entry** — add `"<name>": run_<name>` to
   `COMMAND_TABLE` (and a line in `COMMAND_DESCRIPTIONS`, so the new
   command also shows up in `fixit list`).

Finally, add tests: unit tests for the logic in `tests/`, plus a
command-line test in `tests/test_cli.py` — then run `pytest`.
