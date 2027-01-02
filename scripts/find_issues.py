import json
import subprocess
import sys


def main():
    try:
        result = subprocess.run(
            [
                "gh", "issue", "list",
                "--state", "open",
                "--label", "good first issue",
                "--json", "number,title,assignees",
                "--limit", "1000",
            ],
            capture_output=True,
            text=True,
            check=True,
        )
    except FileNotFoundError:
        print("Error: GitHub CLI (gh) is not installed.")
        return 1
    except subprocess.CalledProcessError as exc:
        print(f"Error running GitHub CLI: {exc.stderr.strip()}")
        return 1

    try:
        issues = json.loads(result.stdout)
    except json.JSONDecodeError:
        print("Error: Could not parse GitHub CLI response.")
        return 1

    unassigned = [
        issue for issue in issues
        if not issue.get("assignees")
    ]

    if not unassigned:
        print("No unassigned good first issues found.")
        return 0

    print("Unassigned good first issues:")
    for issue in unassigned:
        print(f"#{issue['number']}: {issue['title']}")

    return 0


if __name__ == "__main__":
    sys.exit(main())
