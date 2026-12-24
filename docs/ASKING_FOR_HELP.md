# Asking for Help

Stuck? Ask! **No question is too basic**, and maintainers are happy to
help. Sharing a few details up front simply helps someone spot the
problem faster — often in a single reply instead of five back-and-forth
messages.

## Where to ask

- Already working on an issue? Comment on that **issue thread**.
- Have an open pull request? Comment on your **pull request thread**.
- Not sure where a question belongs? Open a new **Question** issue.

If your question is about a red check on GitHub, skim
[When CI fails](WHEN_CI_FAILS.md) first so you can grab the right lines
from the log.

## What to include

1. **What you were trying to do** — Mention the step you are on (for
   example, installing dependencies, running `pytest`, or pushing your
   branch) and what you expected to happen.
2. **What you tried** — Share the exact command(s) you ran and anything
   you already tested to fix it.
3. **The exact error text** — Copy and paste the full error message (or
   the relevant lines from the traceback) into a code block using triple
   backticks (```` ``` ````).
4. **Your operating system and Python version** — Some issues only happen
   on Windows, macOS, Linux, or a specific Python version.

You can check your Python version from your terminal with:

```bash
python --version
```

(If `python` is not found, try `python3 --version`.)

### Paste text, not screenshots or photos

Please **copy and paste error messages as text** instead of uploading a
screenshot or phone photo:

- Text is sharp on every screen, including small phones.
- Maintainers can search, select, and copy pieces of the error to
  reproduce it or look up the cause.
- Text works with screen readers and translation tools.

Only attach a screenshot if the problem is visual (for example, a chart,
diagram, or layout bug on GitHub preview).

## Before you hit send

- Double-check you did not accidentally paste any passwords, tokens, or
  personal file paths you would rather keep private.
- Keep one problem per question so the thread stays easy to follow.

## Examples

### Poor question

> `pytest` isn't working for me. Please help!

Why it is slow to answer: nobody knows which operating system or Python
version you use, which command failed, what you already tried, or what
the actual error says.

### Good question

> Hi! I'm working on #123 and ran into an error while running the test
> suite after setting up my virtual environment.
>
> **What I tried:**
> I created and activated `venv`, ran `pip install -e ".[dev]"`, and
> then ran `pytest`. I expected all tests to pass.
>
> **Environment:**
> - OS: Windows 11 (PowerShell)
> - Python: 3.12.7
>
> **Exact error:**
> ```text
> ModuleNotFoundError: No module named 'fixit'
> ```
>
> I tried closing and reopening the terminal, then re-activating `venv`,
> but I get the same error. What should I check next?

Why it gets a fast answer: it states the goal, the steps already tried,
the environment, and the exact error text — so someone can immediately
help (for example, checking that `pip install -e ".[dev]"` ran inside
the active `venv`, or trying `python -m pytest`).

## Quick template

Copy, fill in the blanks, and post your question:

````markdown
**What I was trying to do:**
<!-- Example: set up the project and run pytest for #123 -->

**What I tried:**
<!-- Commands you ran and what you expected to happen -->

**Environment:**
- OS: <!-- e.g., Windows 11, macOS 15, Ubuntu 24.04 -->
- Python: <!-- output of `python --version` -->

**Exact error:**
```text
<!-- paste the error text here -->
```
````

Back to [Contributing Guide](../CONTRIBUTING.md). You've got this! 💚
