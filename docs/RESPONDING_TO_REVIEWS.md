# Responding to Review Comments

Getting your first review comments can feel a little scary. Take a
breath: a review is a normal conversation about the code, and it is not
a test you can fail. Most pull requests, including ones from experienced
contributors, get a few comments before they are merged. It just means
someone has read your work and wants to help it get in.

This guide shows what to expect, how to push a fix, how to reply to a
comment, and how to mark a conversation as resolved.

## Review comments are about the code, not about you

When a reviewer writes "this function is hard to read" or asks for a
test, they are talking about the change on the screen, not about you as
a person. Reviewers are often volunteers, and they leave comments to
keep the project easy to maintain and to help your pull request get
merged.

A few things that help:

- **A comment is not a rejection.** "Changes requested" means "please
  update this and I will look again", not "go away".
- **Comments are suggestions, not orders.** If you disagree, say so
  politely and explain your reasoning. Reviewers are happy to discuss.
- **It is fine to ask.** If a comment is unclear, reply and ask what
  the reviewer means. Nobody minds a question.
- **You are not alone.** Every contributor gets review comments. It is
  how the code gets better.

## What happens after you open a pull request

1. A maintainer reads your changes and leaves comments on the lines
   they are about.
2. You make any changes you agree with on the **same branch**.
3. You push a new commit and reply to each comment.
4. You mark each conversation as resolved.
5. The reviewer takes another look. When everything is green and
   resolved, your pull request can be merged.

Most pull requests go through more than one round. That is normal.

## How to push a follow-up commit

You do not need a new branch or a new pull request. Keep working on the
same branch: every new commit you push shows up in your pull request.

1. Make sure you are on your pull request's branch:

   ```bash
   git switch <your-branch-name>
   ```

2. Make the changes in your editor, then run the tests:

   ```bash
   pytest
   ```

3. Stage, commit and push only the files you changed:

   ```bash
   git add <file-name>
   git commit -m "Address review: describe what you changed"
   git push origin <your-branch-name>
   ```

4. Open your pull request on GitHub. The new commit is there, and the
   checks run again by themselves.

> **Tip:** Keep each commit small and focused on the review comment it
> answers. "Address review: add test for empty input" is easier to
> follow than "fix stuff".

Do not force-push after a review unless a maintainer asks you to.
Force-pushing rewrites history and can make the reviewer's comments
hard to follow.

## How to reply to a comment

On GitHub, open your pull request and go to the **Files changed** tab
(or the **Conversation** tab). Find the comment, click the **Reply...**
box below it, type your reply, and click **Comment**.

A good reply is short and kind, and it tells the reviewer what you did:

- "Thanks, good catch. I fixed this in commit `abc1234`."
- "I added a test for that case in `tests/test_cli.py`."
- "I am not sure I understand. Do you mean the loop in `count_words`?"

If you disagree with a suggestion, explain why instead of ignoring it:

> "Thanks for the review. I kept this as one function because it is
> only six lines and used once. Would you like me to add a comment
> instead?"

## How to mark a conversation as resolved

When you have made the change or answered the question, mark the
conversation as resolved so the reviewer knows it is done:

1. Open your pull request and click the **Files changed** tab.
2. Find the comment thread.
3. Click **Resolve conversation** at the bottom of the thread.

Resolve a thread only after you have fixed the issue or replied. If you
still have a question or disagree, leave it open and keep the
discussion going. The button is not a way to make a comment disappear;
it is a way to tell the reviewer "done".

## Three examples of review comments and good replies

### Example 1: A request to rename something

> **Reviewer:** Could you rename `c` to `word_count`? A clearer name
> will make this easier to read.

> **Good reply:** Thanks, good point. I renamed it to `word_count` in
> commit `4b2c9d1`. `pytest` passes locally.

**Why it works:** It thanks the reviewer, says exactly what changed,
points to the commit, and tells them the tests still pass.

### Example 2: A question about an edge case

> **Reviewer:** What happens if the input is an empty string? Could you
> add a test for that case?

> **Good reply:** Good catch. An empty string returns `0`, so I added a
> test for it in `tests/test_cli.py` (commit `a1f0e7d`). Let me know if
> you expected a different result.

**Why it works:** It answers the question, adds the test, and gives
the reviewer a chance to say if they expected something else.

### Example 3: A comment you do not understand

> **Reviewer:** Please split this into two functions and drop the loop.

> **Good reply:** Thanks for the review. I am not sure which loop you
> mean. Do you mean the `for` loop in `count_words` around line 14?
> Could you point me to the line? Happy to change it.

**Why it works:** It asks for the details instead of guessing or
getting upset, and it shows you are happy to make the change.

## When you are stuck

Still not sure what a comment means, or how to make the change? Ask in
your pull request thread. See [Asking for Help](ASKING_FOR_HELP.md) for
what to include, and [When CI Fails](WHEN_CI_FAILS.md) if a check turns
red after you push.

You have got this. 💚

Back to [Contributing Guide](../CONTRIBUTING.md). See also
[Reviewing Pull Requests](REVIEWING.md) and
[Writing a Good Pull Request Description](PR_DESCRIPTIONS.md).
