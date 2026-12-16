# When CI Fails

A red check on a first try is normal — almost everyone gets one. CI is
just a robot running `pytest` on a clean machine, and it stops to show
you the same error you would see locally if you knew where to look.
This guide shows you where to look. Nothing is broken permanently:
push a fix to your branch and the check runs again.

## What CI runs here

On every pull request, GitHub Actions runs the test suite twice —
once on Python 3.12 and once on Python 3.13 (.github/workflows/ci.yml).
Both must pass. If only one is red, the error message usually tells
you it is a Python-version difference; read it the same way below.

## How to find the error

1. Open your pull request and click the **Checks** tab (or the red
   ✗ next to the latest commit).
2. Click the failed **Tests** run, then the `Run tests` step. The
   step turns red and the log opens at the bottom.
3. Read the last lines of the log. They name the failing test and
   show an `AssertionError` with the expected and actual values, or
   a traceback ending in the real error (`ImportError`,
   `ModuleNotFoundError`, …).

## See the same error on your computer

CI uses a fresh machine with only the committed files, so reproducing
locally is the fastest way to understand the failure:

```bash
pip install -e ".[dev]"   # once, so your setup matches CI
pytest                    # the same command CI runs
pytest tests/test_cli.py::test_convert_rounds_to_two_decimals_by_default -v   # just one test
```

Fix the error locally until `pytest` passes, then:

```bash
git add <the files you changed>
git commit -m "Fix failing CI checks"
git push
```

Pushing to the same branch updates your pull request automatically
and re-runs the checks.

## Common causes

- **You forgot to `git add` a new file.** Tests pass on your computer
  because the file is sitting untracked on disk, but CI only sees
  committed files — so it fails with an import error. Run
  `git status`, add the missing file, and push again.
- **An import error.** A typo in an import, or a name that exists
  locally but is not part of the project. The traceback's last line
  names the missing module — check the spelling and that the file
  was actually committed.
- **A failing assertion.** The test ran, but the result differed
  from what the test expected. The log shows `assert X == Y` with
  both values: decide which side is wrong, fix the code or the
  test, and re-run locally until green.

One more non-emergency: the **Greeting** workflow sometimes fails at
startup on every branch, including maintainers'. That is the
welcome-bot, not your code. If the **Tests** checks pass and only
Greeting is red, mention it in your pull request and move on.

Still stuck after reading the log? Ask in your pull request thread
and paste the last error lines — maintainers would rather see the
error than guess. 💚
