# VS Code Setup Guide

This guide explains how to configure Visual Studio Code for contributing to this project using Python.

## 1. Open the Project Folder

1. Install [Visual Studio Code](https://code.visualstudio.com/).
2. Install Python 3 from [python.org](https://www.python.org/downloads/).
3. Open VS Code.
4. Select **File → Open Folder**.
5. Choose the cloned `open_source_issue_contribution` repository folder.
6. Wait for VS Code to finish loading the workspace.

Make sure you open the repository root folder rather than an individual file.

## 2. Install the Python Extension

1. Open the Extensions panel using `Ctrl + Shift + X`.
2. Search for **Python**.
3. Install the official Python extension published by Microsoft.
4. Optionally install the **Python Debugger** extension for debugging support.

## 3. Select the Python Interpreter

1. Press `Ctrl + Shift + P` to open the Command Palette.
2. Search for `Python: Select Interpreter`.
3. Select the Python interpreter you want to use.
4. If you have created a virtual environment, select its interpreter.

You can verify the selected interpreter in the VS Code status bar.

If the interpreter is not listed, choose **Enter interpreter path** and browse to the Python executable.

## 4. Create and Activate a Virtual Environment

A virtual environment keeps project dependencies isolated.

Open the integrated terminal using **Terminal → New Terminal**.

Create the environment:

```bash
python -m venv .venv
```

### Windows PowerShell

Activate the environment:

```powershell
.\.venv\Scripts\Activate.ps1
```

If PowerShell blocks script execution, you can use a temporary process-level policy:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

Then run the activation command again.

### Windows Command Prompt

```cmd
.venv\Scripts\activate.bat
```

### Git Bash

```bash
source .venv/Scripts/activate
```

After activation, your terminal should display `(.venv)`.

Select the corresponding `.venv` interpreter in VS Code if it is not selected automatically.

## 5. Use the Integrated Terminal

VS Code provides an integrated terminal so you can execute project commands without leaving the editor.

To open it:

1. Select **Terminal → New Terminal**.
2. Check that the terminal is located in the repository root.
3. Activate your virtual environment.
4. Run the commands required by the project.

For example, check your Python installation:

```bash
python --version
```

Check the Python executable:

```bash
python -c "import sys; print(sys.executable)"
```

Install the project dependencies according to the repository's installation instructions.

## 6. Run Tests from the Testing Panel

VS Code supports running and debugging Python tests through its Testing panel.

1. Install the Python extension.
2. Open the Command Palette.
3. Search for `Python: Configure Tests`.
4. Select the test framework configured by the project, such as pytest.
5. Select the repository's test directory.
6. Open the **Testing** panel from the Activity Bar.
7. Click the refresh button to discover tests.
8. Use the play button beside a test or test group to execute it.

You can also run pytest from the integrated terminal:

```bash
python -m pytest
```

To display more detailed test output:

```bash
python -m pytest -v
```

If pytest is not installed in your environment, install it using:

```bash
python -m pip install pytest
```

Follow the repository's own test instructions if additional dependencies or configuration are required.

## 7. PowerShell vs Git Bash: Virtual Environment Activation

Both terminals can activate the same Python virtual environment, but their activation commands differ.

| Terminal | Activation command |
|---|---|
| PowerShell | `.\.venv\Scripts\Activate.ps1` |
| Command Prompt | `.venv\Scripts\activate.bat` |
| Git Bash | `source .venv/Scripts/activate` |

**Important differences:**

- PowerShell uses a `.ps1` activation script.
- Git Bash uses the Unix-style `source` command.
- PowerShell execution policies may prevent activation scripts from running.
- Git Bash generally does not use PowerShell execution policies.

Choose the activation command that matches your current terminal.

## 8. Troubleshooting

### Python interpreter not detected

- Verify that Python is installed.
- Restart VS Code.
- Run `Python: Select Interpreter` again.

### Virtual environment activation fails

- Verify that `.venv` exists.
- Check that you are using the correct terminal-specific activation command.
- Check PowerShell execution policy restrictions if applicable.

### Tests are not discovered

- Verify that pytest is installed.
- Check the selected Python interpreter.
- Refresh the Testing panel.
- Review the repository's test configuration.

### Dependencies are missing

Install the dependencies using the instructions in the repository's README or contribution guide.

## 9. Ready to Contribute

Once your environment is configured:

1. Read the repository's `CONTRIBUTING.md`.
2. Check the existing issues before starting work.
3. Create a separate branch for your changes.
4. Make focused changes.
5. Run the relevant tests.
6. Review your changes before committing.
7. Open a Pull Request following the project's contribution guidelines.

For more information, refer to the [VS Code Python documentation](https://code.visualstudio.com/docs/python/python-tutorial).

---

**Happy Coding and Open-Source Contributing!**