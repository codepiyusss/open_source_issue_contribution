# Writing a Good Pull Request Description

A clear pull request (PR) description helps maintainers understand your
change in seconds instead of guessing from the diff. It also speeds up
reviews and makes the project history easier to read later.

## What every PR description should answer

1. **What changed?** — One or two plain-English sentences summarizing
   the fix, feature, or doc update.
2. **Why did it change?** — Link the issue it solves using
   `Closes #<number>`.
3. **How did you check it?** — Mention the command(s) you ran (such as
   `pytest`) or note if the change is documentation-only.
4. **Checklist** — Tick the items in the repository's PR template so
   reviewers know nothing was missed.

## Weak vs. strong example (same change)

Suppose you fixed a bug in `count_words` (issue #3) where extra spaces
were counted as words, removed the `@pytest.mark.xfail` marker, and ran
`pytest`.

### Weak description

> Fixed the bug. Updated the file. Please review and merge.

**Why it slows down review:** It does not say *which* bug was fixed,
which issue it closes, whether tests were updated, or whether `pytest`
passed. A maintainer has to read every line of code just to get basic
context.

### Strong description

> ## What does this PR do?
> Fixes `count_words` so multiple spaces and leading/trailing whitespace
> no longer create empty entries in the word count. Also removes the
> `@pytest.mark.xfail` marker on the matching test.
>
> ## Related issue
> Closes #3
>
> ## Testing
> Ran `pytest` locally — all tests pass.
>
> ## Checklist
> - [x] I commented on the issue first and was assigned
> - [x] I removed the `xfail` marker (if fixing a bug)
> - [x] I added or updated tests
> - [x] `pytest` passes locally
> - [x] This PR only addresses one issue

**Why it gets reviewed faster:** A maintainer immediately knows what
changed, sees the linked issue, confirms the `xfail` marker was removed,
and knows the tests pass before even opening the diff.

## How `Closes #<number>` links an issue

Writing `Closes #3` (using your real issue number) in your PR
description tells GitHub to do two helpful things automatically:

- **Links the PR and issue together** in GitHub's sidebar (**Development**
  section), so everyone can see work is in progress.
- **Closes the issue automatically** as soon as your PR is merged into
  the default branch (`main`).

GitHub also recognizes `Fixes #3` and `Resolves #3`, though this
repository prefers `Closes #<number>`. Put it in the PR **description**
(not only in the commit message or PR title) so the link shows up right
away.

Back to [Contributing Guide](../CONTRIBUTING.md). See also
[Reviewing Pull Requests](REVIEWING.md) and
[When CI Fails](WHEN_CI_FAILS.md). 💚
