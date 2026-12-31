# Contributing to issue

Read this guide in [French](CONTRIBUTING.fr.md).
Read this guide in [Hindi](CONTRIBUTING.hi.md).

Thanks for helping! This guide walks you through your first pull request.
For quick answers, see the [Beginner FAQ](docs/FAQ.md).

![Contribution workflow diagram showing 7 steps from picking an issue to merging a pull request: 1. Pick an issue on GitHub and comment to get assigned, 2. Fork on GitHub and clone locally, 3. Create a new branch with git checkout -b, 4. Edit code and run pytest, 5. Commit your changes, 6. Push your branch to your fork, and 7. Open a pull request with Closes #issue, pass CI checks, and get merged.](docs/images/workflow.svg)

## 1. Find an issue

For guidance on how to review pull requests, please check our [Reviewing Guide](docs/REVIEWING.md).
- Browse [open issues](../../issues) and filter by `good first issue`.
### Find unassigned good first issues

You can use the helper script to find open issues labeled `good first issue` that have not been assigned to anyone.

The script requires [GitHub CLI](https://cli.github.com/) to be installed and authenticated. If you haven't authenticated yet, run `gh auth login`.

From the repository root, run:

```bash
python scripts/find_issues.py
```
- See the [Labels Guide](docs/LABELS.md) to understand the repository labels.
- New to GitHub terms? See the [Glossary](docs/GLOSSARY.md).
- Comment on the issue to claim it. Wait for a maintainer to assign it to you.
- One person per issue. If there is no activity for 5 days, it may be reassigned.
- Not sure which issue to pick? See [Choosing an issue](docs/CHOOSING_AN_ISSUE.md).

## 2. Set up locally
```bash
git clone https://github.com/<your-username>/issue.git
cd issue
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -e ".[dev]"
pytest
```
All tests should pass (known bugs show as `xfail`).

New to Git? Check out the [Git Cheat Sheet](docs/GIT_CHEATSHEET.md) for a quick command reference. Never written a test? Start with [Testing with pytest](docs/TESTING.md). New to GitHub words like fork or pull request? See the [Glossary](docs/GLOSSARY.md). New to Python itself? Start with [Python basics for contributors](docs/PYTHON_BASICS.md), a short guide using examples from this codebase.

## Pre-commit hooks

Install pre-commit:

```bash
pip install pre-commit
```

Install the git hooks:

```bash
pre-commit install
```

Run the hooks on all files:

```bash
pre-commit run --all-files
```

## 3. Make your change
```bash
git checkout -b fix-short-description
```
- Fix the bug or build the feature.
- **Remove the `@pytest.mark.xfail` marker** from the test that covers your issue.
- Add tests for new features.
- Keep changes small and focused on one issue.

## 4. Check your work
```bash
pytest
```

## 5. Commit and push

Use a clear message (see [Writing Good Commit Messages](docs/COMMIT_MESSAGES.md) for structure and examples):
```bash
git commit -m "Fix: ignore extra spaces in count_words (closes #3)"
git push origin fix-short-description
```

## 6. Open a Pull Request

Fill in the PR template and write `Closes #<issue-number>`. Not sure what to write? See [Writing a Good Pull Request Description](docs/PR_DESCRIPTIONS.md). A maintainer will review it, usually within a few days.

## Frequently Asked Questions

### How do I keep my fork up to date?

First, make sure your working tree is clean. Commit or stash any uncommitted changes before switching branches.

If you haven't already added the original repository as a remote, add it once:

```bash
git remote add upstream https://github.com/codepiyusss/open_source_issue_contribution.git
```

Fetch the latest changes from the original repository and merge them into your local `main` branch:

```bash
git fetch upstream
git switch main
git merge upstream/main
git push origin main
```

This updates your fork's `main` branch with the latest changes from the original repository.

### How do I resolve a merge conflict?

Merge conflicts happen when Git cannot automatically combine changes.

1. Run `git status` to identify the conflicted files.
2. Open each conflicted file and look for conflict markers (`<<<<<<<`, `=======`, `>>>>>>>`).
3. Edit the files to keep the correct changes and remove the conflict markers.
4. Stage the resolved files:

```bash
git add <file-name>
```

5. Complete the merge:

```bash
git merge --continue
```

If you want to cancel the merge instead, run `git merge --abort`.

### What should I do if CI fails?

1. Open your pull request on GitHub.
2. Check the failed status checks and open the corresponding logs.
3. Identify the cause of the failure.
4. Reproduce the issue locally where possible and fix it.
5. Run the relevant tests before pushing your changes.

After fixing the issue, stage, commit, and push your changes:

```bash
pytest
git add <file-name>
git commit -m "Fix failing CI checks"
git push origin <your-branch-name>
```

If the failure is unrelated to your changes, check the logs and ask a maintainer for guidance. A red check on a first try is normal — see [When CI fails](docs/WHEN_CI_FAILS.md) for how to read the failed run and reproduce it locally.

### How do I add more changes to an already-open pull request?

You do not need to open another pull request.

1. Switch to the branch associated with your existing pull request:

```bash
git switch <your-branch-name>
```

2. Make your additional changes.
3. Stage and commit them:

```bash
git add <file-name>
git commit -m "Update contribution"
```

4. Push to the same branch:

```bash
git push origin <your-branch-name>
```

GitHub will automatically update your existing pull request with the new commits.

## Style
- Python 3.8+, follow PEP 8.
- Add docstrings to new functions.
- Don't reformat code unrelated to your issue.

## Not allowed
- Whitespace-only or empty PRs.
- Changing many unrelated files.
- AI-generated bulk PRs with no understanding of the change.

Questions? Ask in the issue thread. No question is too basic — see [Asking for Help](docs/ASKING_FOR_HELP.md) for what to include so you get a faster answer. 💚
