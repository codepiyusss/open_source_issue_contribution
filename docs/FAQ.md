# Beginner FAQ

New to contributing? Start with the [Contributing Guide](../CONTRIBUTING.md) for the project setup and workflow.

## What if nobody assigns me an issue?

Comment `I'd like to work on this` on the issue and wait for a maintainer to confirm. If you haven't heard back after a few days, leave a polite follow-up or look for another issue.

## Can I work on two issues at once?

Start with one issue at a time so maintainers can review your work easily. Once it is finished, choose another from the [open issues](https://github.com/codepiyusss/open_source_issue_contribution/issues).

## How long should I wait for a review?

The contributing guide suggests reviews usually take a few days. If there is no response after several days, politely follow up on the pull request.

## What if my pull request is closed?

Read the maintainer's explanation and ask for clarification if needed. If the change is still welcome, discuss whether to update the existing pull request or submit a revised one.

## Do I need to be a good programmer to contribute?

You can start with documentation or an easy issue and learn as you go. See [Choosing an Issue](CHOOSING_AN_ISSUE.md) for labels that help you find a suitable task.

## How do I know an issue is available?

Check the assignee, comments and linked pull requests for existing work. If a claim appears inactive for five days, ask a maintainer before taking over.

## How do I run the tests?

Create and activate a virtual environment, then run `pip install -e ".[dev]"` from the repository root. Run `pytest` to check the suite and see [Testing with pytest](TESTING.md) for more examples.

## How do I link my pull request to an issue?

Write `Closes #351` in the pull request description, replacing `351` with the issue number you are addressing. GitHub will link the issue and can close it when the pull request merges into the default branch.

## What if a CI check fails?

Open the pull request's **Checks** tab and read the failing job's log. Follow [When CI Fails](WHEN_CI_FAILS.md) to reproduce the problem or identify an unrelated workflow failure.

## How should I ask for help?

Comment on the issue or pull request with what you tried, your Python version and the relevant error text. See [Asking for Help](ASKING_FOR_HELP.md) for a template you can copy.
