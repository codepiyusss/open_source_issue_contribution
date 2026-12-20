
# First Pull Request Walkthrough

This guide explains how beginners can contribute to an open-source project on GitHub by creating their first Pull Request.

## Prerequisites

Before starting, make sure you have:

- A GitHub account.
- Git installed on your computer.
- A code editor such as Visual Studio Code.
- An open issue you want to work on.

## 1. Fork the Repository

A fork is your own copy of someone else's GitHub repository. It allows you to make changes without directly modifying the original project.

1. Open the original GitHub repository.
2. Click the **Fork** button.
3. Select your GitHub account as the owner.
4. Click **Create fork**.

![GitHub repository page showing the Fork button](images/01-fork.png)

*Figure 1: Click Fork to create your own copy of the repository.*

## 2. Clone the Repository

Cloning downloads your fork from GitHub to your local computer.

1. Open your fork.
2. Click the **Code** button.
3. Select HTTPS and copy the repository URL.
4. Open a terminal.
5. Execute the following commands:

```bash
git clone https://github.com/YOUR-USERNAME/REPOSITORY.git
cd REPOSITORY
```

Replace `YOUR-USERNAME` and `REPOSITORY` with your GitHub username and repository name.

![Terminal showing the repository being cloned](images/02-clone.png)

*Figure 2: Clone your fork to your local computer.*

## 3. Create a Branch

A branch provides a separate workspace for your contribution. It keeps your changes isolated from the main branch.

Create a new branch:

```bash
git switch -c fix-short-description
```

Use a meaningful name that describes your contribution.

![Terminal showing a new branch being created](images/03-create-branch.png)

*Figure 3: Create a separate branch for your contribution.*

## 4. Make Your Changes

Open the cloned project in your code editor.

```bash
code .
```

Locate the file related to your assigned issue and make the required changes.

Check your modified files:

```bash
git status
```

![Code editor showing the modified project file](images/04-edit-file.png)

*Figure 4: Edit the relevant project file to address the issue.*

## 5. Commit Your Changes

A commit saves a snapshot of your changes with a descriptive message.

First, stage the file:

```bash
git add <file-path>
```

Then create a commit:

```bash
git commit -m "Describe your contribution"
```

![Terminal showing a successful Git commit](images/05-commit.png)

*Figure 5: Commit your changes with a clear message.*

## 6. Push Your Changes

Push uploads your local branch and commits to your fork on GitHub.

```bash
git push -u origin fix-short-description
```

After pushing, open your fork on GitHub and locate your new branch.

![GitHub showing the pushed branch](images/06-push.png)

*Figure 6: Push your contribution branch to your GitHub fork.*


## 7. Create a Pull Request

A Pull Request (PR) asks the original project maintainers to review and merge your changes.

1. Open your fork on GitHub.
2. Locate the **Compare & pull request** button for your recently pushed branch.
3. Select the original repository as the base repository.
4. Select the `main` branch as the base branch.
5. Select your fork and contribution branch as the head.
6. Enter a descriptive title and explain your changes.
7. Link the issue using `Closes #ISSUE-NUMBER`, replacing the placeholder with the actual issue number.
8. Review your changes and click **Create pull request**.

![GitHub Compare and pull request button](images/07-create-pr.png)

*Figure 7: Click Compare & pull request to begin.*

![Pull Request comparison page](images/08-pr-preview.png)

*Figure 8: Verify the base and head branches before submitting.*

## 8. After Submitting Your Pull Request

- Wait for the maintainers to review your contribution.
- Respond to review comments.
- Make any requested changes on the same branch.
- Commit and push additional changes when necessary.
- GitHub automatically updates your existing Pull Request.

Congratulations! You have learned the basic workflow for contributing to an open-source project.
