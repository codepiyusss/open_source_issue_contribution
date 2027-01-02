![fixit logo — terminal prompt and checkmark icon representing an open source CLI toolbox](docs/images/logo.svg)

# open_source_issue_contribution

[Español](README.es.md)

**A practice repository for your first open source contribution.** Pick a small issue, fix it, open a pull request and see how GitHub collaboration really works. No experience with big codebases needed.

![License](https://img.shields.io/github/license/codepiyusss/open_source_issue_contribution)
![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen)
[![Good first issues](https://img.shields.io/badge/good%20first%20issues-browse-orange)](https://github.com/codepiyusss/open_source_issue_contribution/issues?q=is%3Aopen+is%3Aissue+label%3A%22good+first+issue%22)
[![GitHub Stars](https://img.shields.io/github/stars/codepiyusss/open_source_issue_contribution)](https://github.com/codepiyusss/open_source_issue_contribution/stargazers)
[![GitHub Forks](https://img.shields.io/github/forks/codepiyusss/open_source_issue_contribution)](https://github.com/codepiyusss/open_source_issue_contribution/forks)
[![Open Issues](https://img.shields.io/github/issues/codepiyusss/open_source_issue_contribution)](https://github.com/codepiyusss/open_source_issue_contribution/issues)
[![Last Commit](https://img.shields.io/github/last-commit/codepiyusss/open_source_issue_contribution)](https://github.com/codepiyusss/open_source_issue_contribution/commits/main)

![Terminal demo of the fixit CLI](docs/images/demo.gif)

## What is this?

`fixit` is a small command line toolbox written in Python: a word counter, a unit converter, a password generator, a JSON formatter and many other tiny tools.

It is **deliberately unfinished**. Some tools contain bugs, some tests are missing and many features have not been built yet. Every one of these problems is an open [issue](https://github.com/codepiyusss/open_source_issue_contribution/issues) written for beginners, with clear steps and hints.

You do not need to be a good programmer. You need to be willing to read, try and ask questions.

## Make your first contribution

![Contribution workflow diagram showing 7 steps from picking an issue to merging a pull request: 1. Pick an issue on GitHub and comment to get assigned, 2. Fork on GitHub and clone locally, 3. Create a new branch with git checkout -b, 4. Edit code and run pytest, 5. Commit your changes, 6. Push your branch to your fork, and 7. Open a pull request with Closes #issue, pass CI checks, and get merged.](docs/images/workflow.svg)

1. **Choose an issue.** Browse the [good first issues](https://github.com/codepiyusss/open_source_issue_contribution/issues?q=is%3Aopen+is%3Aissue+label%3A%22good+first+issue%22). Comment `I'd like to work on this` and wait until a maintainer assigns it to you.
2. **Fork and clone.** Click Fork (top right), then:
   ```bash
   git clone https://github.com/<your-username>/open_source_issue_contribution.git
   cd open_source_issue_contribution
   ```
3. **Set up the project.**
   ```bash
   python -m venv venv
   source venv/bin/activate        # Windows: venv\Scripts\activate
   pip install -e ".[dev]"
   pytest
   ```
   At the start all tests pass. Known bugs show as `xfail`, which means "expected to fail until someone fixes it".
4. **Fix the issue on a new branch.**
   ```bash
   git checkout -b fix-short-description
   ```
   If your issue is a bug, also delete the `@pytest.mark.xfail(...)` line above the matching test.
5. **Test, commit and push.**
   ```bash
   pytest
   git add .
   git commit -m "Fix: short description (closes #12)"
   git push origin fix-short-description
   ```
6. **Open a pull request** and write `Closes #12` (use your issue number) in the description.

The complete guide is in [CONTRIBUTING.md](CONTRIBUTING.md).

Print this one-page cheat sheet and keep it next to your screen. Select the image to open the full-size file.

[![One-page printable cheat sheet of the contribution steps, from picking an issue to a merged pull request, with the key Git and pytest commands.](docs/images/cheatsheet.png)](docs/images/cheatsheet.png)

## Try the tool

```bash
fixit wc "hello world"
fixit convert 100 c2f
fixit password --length 16 --symbols
fixit json '{"name":"fixit"}'
fixit palindrome "Level"
fixit reverse "open source is fun"
fixit roman 1994
fixit uuid
```

Run `fixit --help` to see every command, and `fixit <command> --help` for its options. If the command is not found, use `python -m fixit` instead.

Some answers will be wrong. That is the point. 😉

## Configuration

To set a default password length, create a file named `.fixit.json` in your home directory (`~/.fixit.json`) and save it as UTF-8.

For example, the configuration below sets the length to 16:

```json
{
  "password": {
    "length": 16
  }
}
```

With this configuration, `fixit password` generates a 16-character password. If the file is missing or you leave out `password.length`, the default is 12.

When you specify `--length`, `fixit password` uses that value without reading `~/.fixit.json`. For example, `fixit password --length 8` generates an 8-character password even if the configuration file contains invalid JSON.

If you set `password.length`, use a positive integer. The generated password must be at least 2 characters long, or at least 3 characters when using `--symbols`.

When you omit `--length`, `fixit password` reads `~/.fixit.json` if it exists. In any of the following cases, `fixit` prints an error message and exits with status 1.

- The file exists but `fixit` cannot read it.
- The file contains invalid JSON.
- The password setting is invalid. For example, `password.length` is `0` or `"16"` (a string).

## Issue labels

| Label | Meaning |
|---|---|
| `good first issue` | Ideal for your very first pull request |
| `easy`, `medium`, `hard` | How much work and experience the issue needs |
| `bug` | Something returns a wrong result |
| `feature` | A new command or option |
| `tests` | Write or improve tests |
| `documentation` | Improve docs and guides |
| `tooling` | Setup, packaging and automation |
| `refactor` | Clean up code without changing behavior |

## About the automatic checks

When you open a pull request, one check runs `pytest` for you.

- A red cross on a first try is **normal**. Open the failed step, read the error, fix it and push again. Your pull request updates by itself.
- If you are a first-time contributor, a maintainer may need to click "Approve and run workflows" before the check starts. Please be patient.
- Stuck? Ask in a comment on your pull request. Nobody will mind.

## Ground rules

- One issue per pull request, and comment on the issue before you start.
- Only meaningful contributions are merged. Empty, whitespace-only or spam pull requests will be closed.
- Do not submit changes you do not understand. Ask when something is unclear.
- Be kind and patient. Read the [Code of Conduct](CODE_OF_CONDUCT.md).

## Need help?

Comment on the issue you are working on, or open a new issue and describe what you tried and the exact error you see. Every question is welcome.

## License

MIT. See [LICENSE](LICENSE).

If this repository helped you, give it a star and share it with a friend who wants to start with open source.
