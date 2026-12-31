
import json
import subprocess


def is_unassigned_good_first_issue(issue):
    """Check whether an issue is unassigned and has the good first issue label."""
    has_good_first_issue_label = any(
        label["name"] == "good first issue"
        for label in issue["labels"]
    )

    return has_good_first_issue_label and not issue["assignees"]


def fetch_issues():
    """Fetch open issues from the project's GitHub repository."""
    try:
        result = subprocess.run(
            [
                "gh",
                "issue",
                "list",
                "--repo",
                "codepiyusss/open_source_issue_contribution",
                "--state",
                "open",
                "--json",
                "number,title,labels,assignees",
            ],
            capture_output=True,
            text=True,
            check=True,
        )

        return json.loads(result.stdout)

    except FileNotFoundError:
        print(
            "GitHub CLI (gh) is not installed. "
            "Install it from https://cli.github.com/"
        )
        return None

    except subprocess.CalledProcessError as error:
        print(f"Failed to fetch issues: {(error.stderr or '').strip()}")
        return None

    except json.JSONDecodeError:
        print("Failed to parse the GitHub CLI response.")
        return None


def main():
    """Display unassigned good first issues."""
    issues = fetch_issues()

    if issues is None:
        return 1

    filtered_issues = [
        issue for issue in issues
        if is_unassigned_good_first_issue(issue)
    ]

    if not filtered_issues:
        print("No unassigned good first issues found.")
        return 0

    for issue in filtered_issues:
        print(f"#{issue['number']}: {issue['title']}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
