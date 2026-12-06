# Ajifola Git Training

A practical, beginner-friendly guide to learning Git through hands-on exercises.

This repository teaches the fundamentals of version control, helping beginners track changes, manage project history, work with branches, and maintain their code effectively.

## About This Project

Ajifola Git Training is a practical learning resource for anyone starting their journey with Git.

The training focuses on understanding Git commands and applying them through real exercises rather than memorising commands.

## Who Is This For?

- Beginners learning Git.
- Software development students.
- Programmers improving their version control skills.
- Developers learning Git workflows.

## Prerequisites

- Windows, Linux, or macOS.
- Git installed.
- A terminal or command-line application.
- Basic computer knowledge.

Download Git: https://git-scm.com/downloads

## Getting Started

### 1. Verify Git installation

```bash
git --version
```

### 2. Configure your Git identity

```bash
git config --global user.name "Your Name"
git config --global user.email "your-email@example.com"
```

### 3. Create a practice directory

```bash
mkdir git-practice
cd git-practice
```

### 4. Initialise a repository

```bash
git init
```

## Module 1: Git Fundamentals

Learn how Git tracks changes and maintains project history.

### Check repository status

```bash
git status
```

### Stage files

```bash
git add README.md
git add .
```

### Commit changes

```bash
git commit -m "Initial project commit"
```

### Inspect changes

```bash
git diff
git diff --cached
```

### View commit history

```bash
git log --oneline
```

## Module 2: Branching and Merging

Branches allow developers to work on different features independently.

### List branches

```bash
git branch
```

### Create a branch

```bash
git branch feature-name
```

### Create and switch to a branch

```bash
git switch -c feature-name
```

### Switch branches

```bash
git switch main
```

### Merge branches

```bash
git merge feature-name
```

### Delete a merged branch

```bash
git branch -d feature-name
```

## Understanding Merge Conflicts

A merge conflict occurs when Git cannot automatically combine changes from different branches.

Example:

```text
<<<<<<< HEAD
Your current branch version
=======
Incoming branch version
>>>>>>> feature-name
```

### Resolving a merge conflict

1. Open the affected file.
2. Examine both versions.
3. Choose or combine the content you want.
4. Remove all conflict markers.
5. Stage the resolved file.
6. Complete the merge commit.

```bash
git add README.md
git commit -m "Resolve README merge conflict"
```

## Module 3: Git Internals and Repository Management

Topics:

- Working directory.
- Staging area.
- Git repository.
- Git objects.
- Commits and commit history.
- HEAD and references.
- The .git directory.
- Git configuration levels.

## Module 4: Undoing and Recovering Changes

Learn how to safely correct mistakes.

Commands:

```bash
git restore
git restore --staged
git reset
git revert
```

## Module 5: Advanced Git Commands

Topics:

```bash
git stash
git rebase
git cherry-pick
git tag
git reflog
git show
```

## Module 6: Practical Git Projects

Apply your knowledge through practical exercises:

- Create and manage repositories.
- Track changes across multiple files.
- Maintain commit history.
- Create and manage feature branches.
- Perform different types of merges.
- Resolve merge conflicts.
- Recover previous versions of files.
- Organise software development using Git.

## Recommended Practice

For every exercise:

1. Understand the command.
2. Execute it in a practice repository.
3. Inspect the result.
4. Check the repository status.
5. Review the commit history.

## Project Maintainer

**Ajifola**

A practical Git learning resource.

---

**Learn. Practise. Understand. Master Git.**

This project is maintained by Ajifola and welcomes Git learners.

Git is an essential skill for software developers.
