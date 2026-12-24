# Tutorial: Fix a Bug from Start to Finish

This step-by-step walkthrough follows a **real bug fix** from this
repository's history — commit `c6d2c8d` (*"fix: generated password is one
character too short"*) — so you can see every command, file edit, test
run, and pull request step in action.

> Because this bug is already fixed on `main`, the current
> `fixit/password.py` and `tests/test_password.py` look different today.
> You can inspect the exact historical commit anytime with:
>
> ```bash
> git show c6d2c8d
> ```

---

## 1. Read the issue and claim it

Start by reading the issue carefully before touching any code:

- **Problem:** `generate(12)` returns an 11-character password instead
  of 12 characters.
- **Files involved:** `fixit/password.py` and `tests/test_password.py`.
- **Rule:** Comment `I'd like to work on this` and wait until a
  maintainer assigns it to you.

---

## 2. Create a new branch

Never make changes directly on `main`. Update your branch and create a
short, descriptive feature branch:

```bash
git switch main
git checkout -b fix-password-length
```

---

## 3. Find the code and reproduce the bug

Check `tests/test_password.py` first. Known bugs in this repository are
marked with `@pytest.mark.xfail` ("expected to fail"):

```python
import pytest
from fixit.password import generate


@pytest.mark.xfail(reason="Known bug: password is one character too short")
def test_length():
    assert len(generate(12)) == 12


def test_no_digits():
    assert not any(c.isdigit() for c in generate(50, use_digits=False))


@pytest.mark.xfail(reason="Known bug: length < 1 is not validated")
def test_invalid_length():
    with pytest.raises(ValueError):
        generate(0)
```

Run `pytest` on that file to see the starting state:

```bash
pytest tests/test_password.py -v
```

Output before the fix:

```text
tests/test_password.py::test_length XFAIL (Known bug: password is on...) [ 33%]
tests/test_password.py::test_no_digits PASSED                            [ 66%]
tests/test_password.py::test_invalid_length XFAIL (Known bug: length...) [100%]

1 passed, 2 xfailed
```

Now open `fixit/password.py` (as it looked at `c6d2c8d~1`):

```python
"""Random password generator."""
import random
import string


def generate(length: int = 12, use_digits: bool = True, use_symbols: bool = False) -> str:
    """Return a random password of the given length."""
    chars = string.ascii_letters
    if use_digits:
        chars += string.digits
    if use_symbols:
        chars += string.punctuation
    return "".join(random.choice(chars) for _ in range(length - 1))
```

Look at the last line:

```python
range(length - 1)
```

When `length` is `12`, `range(11)` only picks 11 characters — an
off-by-one bug!

---

## 4. Write the fix and remove `@pytest.mark.xfail`

Make the smallest change that fixes **only** this bug.

### `fixit/password.py`

Before:

```python
    return "".join(random.choice(chars) for _ in range(length - 1))
```

After:

```python
    return "".join(random.choice(chars) for _ in range(length))
```

### `tests/test_password.py`

Remove the `@pytest.mark.xfail` line above `test_length` (leave the
other `xfail` marker untouched — that is a separate bug):

Before:

```python
@pytest.mark.xfail(reason="Known bug: password is one character too short")
def test_length():
    assert len(generate(12)) == 12
```

After:

```python
def test_length():
    assert len(generate(12)) == 12
```

---

## 5. Run `pytest`

Verify your fix with `pytest`:

```bash
pytest tests/test_password.py -v
```

Output after the fix:

```text
tests/test_password.py::test_length PASSED                               [ 33%]
tests/test_password.py::test_no_digits PASSED                            [ 66%]
tests/test_password.py::test_invalid_length XFAIL (Known bug: length...) [100%]

2 passed, 1 xfailed
```

Then run the full test suite before committing to make sure nothing else
broke:

```bash
pytest
```

---

## 6. Inspect your diff, commit, and push

Check that you only changed the files for this one issue:

```bash
git status
git diff
```

The exact diff from commit `c6d2c8d`:

```diff
diff --git a/fixit/password.py b/fixit/password.py
--- a/fixit/password.py
+++ b/fixit/password.py
@@ -10,4 +10,4 @@ def generate(length: int = 12, use_digits: bool = True, use_symbols: bool = Fals
         chars += string.digits
     if use_symbols:
         chars += string.punctuation
-    return "".join(random.choice(chars) for _ in range(length - 1))
+    return "".join(random.choice(chars) for _ in range(length))
diff --git a/tests/test_password.py b/tests/test_password.py
--- a/tests/test_password.py
+++ b/tests/test_password.py
@@ -2,7 +2,6 @@ import pytest
 from fixit.password import generate


-@pytest.mark.xfail(reason="Known bug: password is one character too short")
 def test_length():
     assert len(generate(12)) == 12
```

Stage, commit with a clear message, and push your branch to your fork:

```bash
git add fixit/password.py tests/test_password.py
git commit -m "fix: generated password is one character too short"
git push -u origin fix-password-length
```

---

## 7. Open a pull request

On GitHub, click **Compare & pull request** on your fork, fill in the PR
template, and reference the issue with `Closes #<issue-number>`:

```markdown
## What does this PR do?
Fixes `generate()` in `fixit/password.py` to use `range(length)` instead
of `range(length - 1)` so generated passwords match the requested length,
and removes the `@pytest.mark.xfail` marker from `test_length`.

## Related issue
Closes #<issue-number>

## Checklist
- [x] I commented on the issue first and was assigned
- [x] I removed the `xfail` marker (if fixing a bug)
- [x] I added or updated tests
- [x] `pytest` passes locally
- [x] This PR only addresses one issue
```

Wait for the CI check to turn green, respond kindly to any review
comments, and celebrate when your PR is merged! 🎉

Back to [Contributing Guide](../CONTRIBUTING.md). See also
[Testing with pytest](TESTING.md),
[Git Cheat Sheet](GIT_CHEATSHEET.md), and
[When CI Fails](WHEN_CI_FAILS.md). 💚
