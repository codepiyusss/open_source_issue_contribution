# Guide to Reviewing Pull Requests

Reviewing other people's work is a valuable contribution. It helps maintain code quality, shares knowledge across the team, and supports your fellow developers.

## The Review Checklist

When reviewing a pull request, check the following:

1. **Scope of the Change:** Does the PR do only what it claims to do? Is it free of unrelated refactoring or scope creep?
2. **Tests:** Are there appropriate tests included for bug fixes or new features? Do all existing and new tests pass?
3. **Style:** Does the code follow the project's established style guide and conventions?
4. **Description:** Does the pull request have a clear description explaining the motivation and solution?
5. **Linked Issue:** Is the pull request linked to a corresponding issue if applicable?

## Examples of Constructive Review Comments

### Example 1
> "Could we extract this validation logic into a helper function? It might make it easier to unit test independently."
* **Why it's good:** It is polite, suggests an improvement rather than demanding it, and explains the reasoning behind the suggestion.

### Example 2
> "I noticed that this edge case might cause a `KeyError` if the dictionary is empty. What do you think about using `.get('key')` here instead?"
* **Why it's good:** It points out a specific bug risk kindly and offers a concrete, helpful alternative.

### Example 3
> "Great job writing tests for this new module! Just a small note: we usually name test files with a `test_` prefix."
* **Why it's good:** It starts with positive reinforcement, acknowledges good work, and gives a clear, specific style tip.

---

*Remember: Be kind and specific. Suggest, do not demand.*
