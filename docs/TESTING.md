# Testing with pytest

Never written a test before? Perfect — this repo is where you learn.
A test is just a small Python function that checks your code does
what it promises. If your change moves, breaks, or extends a
command, a test proves it and stops it breaking later.

## Running tests

After the setup in [CONTRIBUTING.md](../CONTRIBUTING.md), run the
whole suite:

```bash
pytest
```

- Every test passes: you see dots and a summary like
  `300 passed`. That is a green run.
- A test fails: pytest prints the test name and the assertion that
  failed, with the expected and actual values. Read the last lines
  first — they tell you what was checked. (CI failing instead?
  See [WHEN_CI_FAILS.md](WHEN_CI_FAILS.md).)

Run fewer tests while you work:

```bash
pytest tests/test_wordcount.py          # one file
pytest tests/test_wordcount.py::test_count_lines_empty -v   # one test, verbose
pytest -k count_lines                   # tests whose name contains "count_lines"
```

## Writing your first test

Tests live in `tests/`, one file per tool. The smallest useful test
calls a function and asserts the result — here is a real one from
`tests/test_wordcount.py`:

```python
def test_count_lines_empty():
    assert count_lines("") == 0
```

That is the whole pattern: give an input, state the expected
output. New tests go in the matching test file (for a new command,
`tests/test_<module>.py`, plus a command-line test in
`tests/test_cli.py`). If your issue says "tests only", do not
change the code — add the test, and if it exposes a real bug,
mark it `xfail` (below) instead of fixing the code in that PR.

## What `xfail` means here

`xfail` marks a test that is *expected to fail* because it describes
a known bug that has not been fixed yet. It looks like this (an invented
example, not a test currently in the suite):

```python
@pytest.mark.xfail(reason="count_lines counts trailing blank lines")
def test_count_lines_blank_tail():
    assert count_lines("a\n\n") == 1
```

An `xfail` test does not block CI — pytest reports it separately
(`xfailed`) instead of failing the run. The rules in this repo:

- Leave the marker on tests for known, unfixed bugs, with a clear
  `reason=` so the next person understands the gap.
- When your pull request fixes the bug, **remove the `xfail`
  marker** so the test must pass from then on (the pull request
  template has a checklist item for this).
- Never `xfail` a test just to make CI go green without a reason.
