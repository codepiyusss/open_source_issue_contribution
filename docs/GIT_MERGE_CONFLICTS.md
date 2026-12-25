# Understanding and Resolving Git Merge Conflicts

Merge conflicts are a normal part of working with Git, especially when multiple people work on the same project.

A merge conflict happens when Git cannot automatically combine changes from different branches. This usually occurs when two branches modify the same part of a file differently.

Don't panic when you encounter one! It simply means Git needs you to decide which changes should be kept.

## 1. Understanding Conflict Markers

When Git encounters a conflict, it inserts special markers into the affected file.

For example:

```text
<<<<<<< HEAD
Learning Git collaboration
=======
Learning Git conflict resolution
>>>>>>> feature/update-readme
```

Here's what each marker means:

- `<<<<<<< HEAD`: Marks the beginning of the current branch's version.
- `=======`: Separates the current branch's changes from the incoming branch's changes.
- `>>>>>>> feature/update-readme`: Marks the end of the incoming branch's version.

The markers are temporary. They must be removed when resolving the conflict.

## 2. Resolving Conflicts Manually in VS Code

You can resolve a conflict by editing the affected file yourself.

1. Open the file containing the conflict in VS Code.
2. Locate the conflict markers.
3. Read both versions of the content.
4. Decide whether to keep the current version, the incoming version, or combine both.
5. Remove the conflict markers and any unwanted text.
6. Save the file.

For example, you could replace the conflicting section with:

```text
Learning Git collaboration and conflict resolution.
```

The file should contain the final version without any conflict markers.

(VS Code also shows clickable options like Accept Current Change, Accept Incoming Change, and Accept Both Changes above the markers if you'd rather not edit them manually.)

## 3. Resolving Conflicts Using the GitHub Web Editor

GitHub also provides a way to resolve certain merge conflicts directly in the browser.

1. Open the pull request containing the conflict.
2. Look for the merge conflict notification.
3. Click **Resolve conflicts**, if the option is available.
4. GitHub will display the conflicting sections in an editor.
5. Review both versions and edit the file to produce the desired final content.
6. Remove the conflict markers and unwanted changes.
7. Click **Mark as resolved**.
8. Click **Commit merge** to save the resolution.

**Note:** GitHub's web editor does not support every type of conflict. For more complicated conflicts, use the command line locally.

## 4. Resolving Conflicts Using the Command Line

The command line gives you more control over the merge process.

### Step 1: Switch to the branch receiving the changes

```bash
git switch main
```

### Step 2: Merge the other branch

```bash
git merge feature/update-readme
```

If there is a conflict, Git will display an error similar to this.

**Real output from my practice repository:**

```text
Auto-merging README.md
CONFLICT (content): Merge conflict in README.md
Automatic merge failed; fix conflicts and then commit the result.
```

### Step 3: Check the merge status

```bash
git status
```

**Real output from my practice repository:**

```text
On branch main
You have unmerged paths.
  (fix conflicts and run "git commit")
  (use "git merge --abort" to abort the merge)

Unmerged paths:
  (use "git add <file>..." to mark resolution)
        both modified:   README.md

no changes added to commit (use "git add" and/or "git commit -a")
```

### Step 4: Inspect the conflicting changes

Run:

```bash
git diff
```

**Real output from my practice repository:**

```text
diff --cc README.md
index 92f26ba,0ef28b4..0000000
--- a/README.md
+++ b/README.md
@@@ -1,1 -1,1 +1,5 @@@
++<<<<<<< HEAD
 +Learning Git collaboration
++=======
+ Learning Git conflict resolution
++>>>>>>> feature/update-readme
```

### Step 5: Resolve the conflict

Open `README.md` in your editor and choose the final content.

For this example, I combined both versions:

```text
Learning Git collaboration and conflict resolution.
```

Save the file.

### Step 6: Stage the resolved file

Tell Git that the conflict has been resolved:

```bash
git add README.md
```

Check the status:

```bash
git status
```

Git should now report that all conflicts are fixed and the changes are staged.

### Step 7: Complete the merge

Commit the resolution:

```bash
git commit -m "Resolve README merge conflict"
```

The merge is now complete.

## 5. A Real Merge Conflict: My Practice Experiment

To understand merge conflicts better, I created a separate practice repository and deliberately generated a conflict.

I started with an initial commit, created a branch called `feature/update-readme`, and changed the same line differently on both branches.

These are the actual commits from my experiment:

```text
[main (root-commit) 91a2174] Initial commit
[feature/update-readme 46cc54d] Update README from feature branch
[main c515eaf] Update README from main
```

When I merged the feature branch into main, Git reported a content conflict in `README.md`.

After manually resolving the conflict and committing the result, I inspected the Git history.

**Real output from my practice repository:**

```text
*   b6c8ad1 (HEAD -> main) Resolve README merge conflict
|\  
| * 46cc54d (feature/update-readme) Update README from feature branch
* | c515eaf Update README from main
|/  
* 91a2174 Initial commit
```

The graph shows both branches joining at the merge commit `b6c8ad1`.

This confirmed that the conflict was successfully resolved and the merge completed.

## 6. Useful Tips for Beginners

- Always read both versions before resolving a conflict.
- Don't delete changes without understanding what they do.
- You can keep one version or combine both when appropriate.
- Remove all conflict markers before staging the file.
- Run `git status` to check whether conflicts remain.
- If you want to cancel an unfinished merge use `git merge --abort`.

## Conclusion

Git cannot always decide how to combine changes from different branches. When that happens, you need to review the differences and choose what the final file should contain.

Understanding the conflict markers, reviewing the competing changes, and resolving them carefully will make working with branches and pull requests much easier.

**Remember:** Git handles the merging, but you decide how conflicting changes should come together.