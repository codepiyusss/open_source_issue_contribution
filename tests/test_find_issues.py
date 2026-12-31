
import json
import subprocess

from scripts import find_issues


def test_unassigned_good_first_issue():
    issue = {
        "labels": [{"name": "good first issue"}],
        "assignees": [],
    }

    assert find_issues.is_unassigned_good_first_issue(issue) is True


def test_issue_without_good_first_issue_label():
    issue = {
        "labels": [{"name": "bug"}],
        "assignees": [],
    }

    assert find_issues.is_unassigned_good_first_issue(issue) is False


def test_assigned_good_first_issue():
    issue = {
        "labels": [{"name": "good first issue"}],
        "assignees": [{"login": "someone"}],
    }

    assert find_issues.is_unassigned_good_first_issue(issue) is False


def test_fetch_issues_success(monkeypatch):
    expected_issues = [{"number": 484, "title": "Example"}]

    class MockResult:
        stdout = json.dumps(expected_issues)

    def mock_run(*args, **kwargs):
        return MockResult()

    monkeypatch.setattr(find_issues.subprocess, "run", mock_run)

    assert find_issues.fetch_issues() == expected_issues


def test_fetch_issues_gh_not_installed(monkeypatch, capsys):
    def mock_run(*args, **kwargs):
        raise FileNotFoundError

    monkeypatch.setattr(find_issues.subprocess, "run", mock_run)

    assert find_issues.fetch_issues() is None
    assert "GitHub CLI (gh) is not installed" in capsys.readouterr().out


def test_fetch_issues_command_failure(monkeypatch, capsys):
    def mock_run(*args, **kwargs):
        raise subprocess.CalledProcessError(
            1, "gh", stderr="Authentication failed"
        )

    monkeypatch.setattr(find_issues.subprocess, "run", mock_run)

    assert find_issues.fetch_issues() is None
    assert "Authentication failed" in capsys.readouterr().out


def test_fetch_issues_invalid_json(monkeypatch, capsys):
    class MockResult:
        stdout = "invalid json"

    def mock_run(*args, **kwargs):
        return MockResult()

    monkeypatch.setattr(find_issues.subprocess, "run", mock_run)

    assert find_issues.fetch_issues() is None
    assert "Failed to parse" in capsys.readouterr().out


def test_main_displays_filtered_issues(monkeypatch, capsys):
    issues = [
        {
            "number": 484,
            "title": "Example issue",
            "labels": [{"name": "good first issue"}],
            "assignees": [],
        },
        {
            "number": 485,
            "title": "Assigned issue",
            "labels": [{"name": "good first issue"}],
            "assignees": [{"login": "someone"}],
        },
    ]

    monkeypatch.setattr(find_issues, "fetch_issues", lambda: issues)

    assert find_issues.main() == 0
    assert capsys.readouterr().out == "#484: Example issue\n"


def test_main_no_matching_issues(monkeypatch, capsys):
    monkeypatch.setattr(find_issues, "fetch_issues", list)

    assert find_issues.main() == 0
    assert "No unassigned good first issues found." in capsys.readouterr().out


def test_main_fetch_failure(monkeypatch):
    monkeypatch.setattr(find_issues, "fetch_issues", lambda: None)

    assert find_issues.main() == 1
