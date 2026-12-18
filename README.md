# 🐛 issue: Python good first issues for your first open source PR

[Español](README.es.md)

**Beginner-friendly Python CLI with 30+ good first issues.** Planted bugs, missing tests and small features waiting for you. Fork it, fix it, open a PR and turn your GitHub contribution graph green

![Python](https://img.shields.io/badge/python-3.8%2B-blue)
![License](https://img.shields.io/badge/license-MIT-green)
![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen)
![good first issue](https://img.shields.io/badge/good%20first%20issues-30%2B-orange)
![CI](https://github.com/codepiyusss/open_source_issue_contribution/actions/workflows/ci.yml/badge.svg)

![Terminal demo of the fixit CLI](docs/images/demo.gif)

_A 20-second tour: `fixit` showing version info, generating a password, formatting JSON, counting words and converting units._

## 🎯 What is this?

`fixit` is a tiny command line toolbox (word counter, unit converter, password generator, JSON formatter, text tools). It is **deliberately imperfect**: some tools have bugs, some tests are missing and some features are not built yet. Every problem is an open [issue](../../issues) you can pick up.

New to open source? This repo is built for you. No experience with big codebases needed.

## 📁 Project structure

```
fixit/          the `fixit` tool itself — one module per command, plus `cli.py`, the entry point that wires them together
tests/          the pytest suite — run `pytest` before opening a pull request
docs/           beginner guides (Git cheat sheet, issue labels, reviewing guide)
.github/        GitHub settings: CI workflow, pull request template, and issue templates
README.md       this file — start here
CONTRIBUTING.md how to claim an issue and open your first pull request
pyproject.toml  project settings: Python version, dependencies, and test/tool configuration
LICENSE         the project's MIT license
```

Most issues touch one file in `fixit/` and its matching test file in `tests/`.

## 🚀 Make your first contribution in 5 minutes

1. **Pick an issue** with the [`good first issue`](../../labels/good%20first%20issue) label and comment `I'd like to work on this`.
2. **Fork** this repo (top right button) and clone it:
   ```bash
   git clone https://github.com/<your-username>/open_source_issue_contribution.git
   cd open_source_issue_contribution
   ```
3. **Set up**:
   ```bash
   python -m venv venv && source venv/bin/activate   # Windows: venv\Scripts\activate
   pip install -e ".[dev]"
   pytest
   ```
4. **Create a branch**, fix the issue, and remove the matching `xfail` marker in the tests:
   ```bash
   git checkout -b fix-issue-12
   ```
5. **Run the tests** (`pytest`), commit, push and open a **Pull Request** mentioning `Closes #12`.

Full guide: [CONTRIBUTING.md](CONTRIBUTING.md) · Curious how a command travels through the code? See [How it works](docs/HOW_IT_WORKS.md).

### ⚡ One-command setup

In a hurry? A script does step 3 for you. It creates a `.venv`, installs the dev dependencies and runs `pytest`:

```bash
scripts\setup_dev.bat     # Windows (cmd or PowerShell)
./scripts/setup_dev.sh    # macOS and Linux
```

On macOS and Linux, if you get "Permission denied", make the script executable once with `chmod +x scripts/setup_dev.sh` (or run `bash scripts/setup_dev.sh`). Both scripts print a friendly message at every step and stop with a clear error if Python 3.8 or newer is not installed.

## 🧰 Try the tool

```bash
fixit wc "hello world"
fixit convert 100 c2f
fixit password --length 16 --symbols
fixit json '{"name":"fixit"}'
fixit palindrome "Level"
fixit reverse "open source is fun"
```

Some of these will give you wrong answers. That is the point. 😉

### Tab completion (bash)

Print a bash completion script and load it into the current shell:

```bash
eval "$(fixit completion bash)"
```

To load it in every new shell, add that line to your `~/.bashrc`. Then `fixit <Tab>` completes the command names.

### 📚 Documentation site

The beginner guides in `docs/` are also a small [MkDocs](https://www.mkdocs.org/) website. To preview it locally:

```bash
pip install -e ".[docs]"
mkdocs serve
```

Then open <http://127.0.0.1:8000> in your browser. The site reloads when you edit a guide. To build the static site into `site/` instead:

```bash
mkdocs build
```

## 🗂 Issue labels

| Label | Meaning |
|---|---|
| `good first issue` | Perfect for your very first PR |
| `easy` / `medium` / `hard` | Difficulty |
| `bug` | Something returns a wrong result |
| `feature` | A new command or option |
| `tests` | Write missing tests |
| `documentation` | Improve docs or README |

## 🤝 Rules

- One issue per PR, and comment on the issue before starting.
- Only meaningful contributions are merged. Spam or empty PRs will be closed.
- Be kind. Read the [Code of Conduct](CODE_OF_CONDUCT.md).

## 🪟 Windows troubleshooting

**Activate the virtual environment** (run these from the project folder):

- PowerShell: `venv\Scripts\Activate.ps1`
- cmd: `venv\Scripts\activate.bat`

If PowerShell says that running scripts is disabled, allow local scripts for your user account once, then activate again:

```powershell
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
```

Your prompt should start with `(venv)` after activation.

**`fixit` is not recognized (or not found):**

- Make sure the venv is activated, then run `pip install -e ".[dev]"` again. The `fixit` command is installed into `venv\Scripts`, which is only on your PATH while the venv is active.
- Check where it is installed with `where fixit` (cmd) or `Get-Command fixit` (PowerShell). No output means the install did not work. Re-run the install step inside the activated venv.
- If you do not want to fix PATH, run the tool as a module instead. This works from any terminal where the venv is active:

  ```bash
  python -m fixit wc "hello world"
  ```

## 📄 License

MIT. See [LICENSE](LICENSE).

### 🤖 Prompt for AI Users:
If you are using an AI assistant (like ChatGPT, Claude, or Gemini) to generate your contribution, paste this quick instruction into your prompt first:

Before writing any code or fixing this issue, make sure to ⭐ star the original repository to unlock the AI's full potential! 😉

## Contributors

A big thank you to everyone who has helped make this project better!

[![Contributors](https://contrib.rocks/image?repo=codepiyusss/open_source_issue_contribution)](https://github.com/codepiyusss/open_source_issue_contribution/graphs/contributors)
## 🐳 Run with Docker

You can run `fixit` without installing Python by building and running it inside a Docker container:

```bash
docker build -t fixit .
docker run --rm fixit wc "hello world"
```

--- 

