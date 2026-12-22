# Writing Good Commit Messages

A commit message is a short note explaining **what** a change does and
**why**. Clear messages help maintainers review your work faster and
make `git log` useful months later when someone checks why a line was
changed.

## Structure of a good commit message

For most contributions in this repository, a single clear line is plenty:

```text
<type>: <short summary in the present tense> (closes #<number>)
```

- **Type (optional but helpful):** A short label describing the kind of
  change:
  - `fix` — bug fix (e.g., wrong output in a command)
  - `feat` — new command or option
  - `test` — adding or improving tests
  - `docs` — README, guides, or comments
  - `refactor` — clean-up without changing behavior
- **Short summary:** Keep it under ~50–70 characters. Write it like an
  instruction ("ignore extra spaces", not "ignored extra spaces" or
  "ignoring extra spaces"). Skip the trailing period.
- **Issue reference (optional):** Adding `(closes #3)` links the commit
  to the issue you are working on.

If a change needs extra context (for example, *why* you chose one
approach over another), leave a blank line after the summary and add a
short body:

```text
fix: ignore extra spaces in count_words (closes #3)

Using str.split() without an argument collapses multiple spaces and
strips leading/trailing whitespace so empty strings are not counted.
```

## Bad vs. better examples

All examples below use real commands and files from `fixit`:

| Bad message | Better message | Why it is better |
|---|---|---|
| `fix bug` | `fix: ignore extra spaces in count_words (closes #3)` | Names the exact function, what changed, and the issue number |
| `updated tests` | `test: add edge cases for km_to_miles` | Explains *which* function the new tests cover |
| `changes` | `docs: add troubleshooting tip to CONTRIBUTING.md` | Tells readers what doc changed without opening the diff |
| `fixed palindrome thingy lol` | `fix: handle mixed case in palindrome check` | Stays clear, specific, and professional |
| `wip` | `feat: add vowels count command with tests` | Describes the completed change instead of a placeholder |

## Quick tips

- **One idea per commit.** If you fix a bug *and* edit an unrelated doc,
  put them in separate commits (and separate pull requests).
- **Skip vague words** like `stuff`, `misc`, `update`, `final`, or
  `asdf`.
- **Check your staging first** with `git status` and `git diff --staged`
  so your message matches what is actually in the commit.
- Need a reminder of the `git add` / `git commit` commands? See the
  [Git Cheat Sheet](GIT_CHEATSHEET.md).

## Fixing a typo in your last commit message

If you have **not pushed yet**, you can replace the most recent commit
message with:

```bash
git commit --amend -m "fix: ignore extra spaces in count_words (closes #3)"
```

Back to [Contributing Guide](../CONTRIBUTING.md). 💚
