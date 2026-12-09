Ajifola Git Training
A practical, beginner-friendly, hands-on course for learning Git, GitHub, collaboration workflows, GitHub Actions, CI/CD, and deployment.
Maintainer: Ajifola  
Repository: https://github.com/Ajifola/ajifola-git-training
This guide is designed to help another learner reproduce the work—not merely read a list of completed topics. Each lesson explains the goal, commands or configuration, what they do, and how to check the result.
> **Learning approach:** Work through the lessons in order. Run the commands in your own practice repository, inspect the output, and do not move on until you understand what changed.
---
Table of contents
Prerequisites and setup
Lesson 1 — Git fundamentals
Lesson 2 — Branching and merging
Lesson 3 — GitHub fundamentals
Lesson 4 — Push, pull, and remote collaboration
Lesson 5 — Pull requests and code review
Lesson 6 — GitHub Actions and continuous integration
Lesson 7 — Feature-branch workflow practice
Lesson 8 — Pull request rules and branch protection
Lesson 9 — Releases and semantic versioning
Lesson 10 — Advanced Git tools
Lesson 11 — GitHub repository security
Lesson 12 — GitHub Projects
Lesson 13 — Project automation
Lesson 14 — Advanced GitHub Actions workflow
Lesson 15 — Protected production deployment
Troubleshooting guide
Final practice checklist
---
Prerequisites and setup
What you need
Windows, Linux, or macOS.
Git installed.
A terminal (PowerShell is used in the examples).
A GitHub account.
A code editor such as Visual Studio Code.
Python 3.12 or a compatible Python installation for the CI example.
Download Git: https://git-scm.com/downloads
1. Check Git
```powershell
git --version
```
This prints the installed Git version. If the command is not recognised, install Git and reopen your terminal.
2. Configure your Git identity
```powershell
git config --global user.name "Ajifola"
git config --global user.email "your-email@example.com"
```
Replace the email with the email address you want associated with your commits.
Check the values:
```powershell
git config --global --list
```
`--global` applies the setting to your user account on this computer. A repository-specific setting can override it.
3. Create a practice repository
```powershell
mkdir git-practice
cd git-practice
git init
```
`mkdir` creates a folder.
`cd` enters the folder.
`git init` creates a Git repository in the current folder.
Check the repository:
```powershell
git status
```
4. Open the folder in VS Code (optional)
```powershell
code .
```
The dot means “the current directory”.
---
Lesson 1 — Git fundamentals
Objective
Understand how Git tracks files and records snapshots of your project.
The three main areas
Working directory: the files you are editing.
Staging area: the changes selected for the next commit.
Repository: the committed project history stored by Git.
1. Create a file
```powershell
Set-Content README.md "# My Git Practice"
```
This creates `README.md` and writes a heading into it.
2. Check the status
```powershell
git status
```
Git should show `README.md` as an untracked file.
3. Stage the file
```powershell
git add README.md
git status
```
`git add` stages the current contents of the file. Staging means you have selected those changes for the next commit.
To stage all changes in the current directory:
```powershell
git add .
```
4. Commit the staged changes
```powershell
git commit -m "Add initial README"
```
A commit records the staged snapshot in the repository history. The message briefly describes the change.
5. Inspect changes
Make another edit:
```powershell
Add-Content README.md "This is my first Git exercise."
```
Then run:
```powershell
git diff
```
`git diff` shows unstaged changes.
Stage the edit and inspect the staged version:
```powershell
git add README.md
git diff --cached
```
`git diff --cached` shows changes staged for commit.
Commit the edit:
```powershell
git commit -m "Add project description"
```
6. View history
```powershell
git log --oneline
```
This displays a compact list of commits. Each commit has a short identifier and message.
Checkpoint: You should be able to explain the difference between `git add`, `git commit`, and `git status`.
---
Lesson 2 — Branching and merging
Objective
Create separate lines of work so a feature can be developed without directly changing the main branch.
1. List branches
```powershell
git branch
```
The asterisk marks the branch you are currently on.
2. Create and switch to a feature branch
```powershell
git switch -c feature/profile
```
This creates `feature/profile` and switches to it.
The older equivalent is:
```powershell
git checkout -b feature/profile
```
3. Make a change and commit it
```powershell
Set-Content profile.txt "Ajifola profile feature"
git add profile.txt
git commit -m "Add profile feature"
```
4. Return to main
```powershell
git switch main
```
The new file should not be present on `main` yet because the feature commit belongs to the feature branch.
5. Merge the feature
```powershell
git merge feature/profile
```
This integrates the feature branch's changes into the current branch (`main`).
6. Delete the merged branch
```powershell
git branch -d feature/profile
```
Delete a local branch only after its work has been merged or is no longer needed.
Understanding merge conflicts
A conflict occurs when Git cannot automatically combine changes—for example, when two branches edit overlapping lines in the same file.
Git marks the conflicting section with markers similar to:
```text
<<<<<<< HEAD
Content on the current branch
=======
Content from the branch being merged
>>>>>>> feature-name
```
To resolve it:
Open the conflicted file.
Decide what the final content should be.
Remove the conflict markers.
Save the file.
Stage the resolved file.
Complete the merge.
```powershell
git add README.md
git commit -m "Resolve README merge conflict"
```
The exact completion command can differ depending on whether Git has already prepared a merge commit. Follow the message shown by Git.
Checkpoint: Explain why a developer might create a feature branch instead of making every change directly on `main`.
---
Lesson 3 — GitHub fundamentals
Objective
Understand how GitHub hosts Git repositories and provides collaboration features.
Git is the version-control system. GitHub is a hosting and collaboration platform for Git repositories.
1. Create a GitHub repository
On GitHub:
Sign in.
Select New repository.
Enter a repository name, such as `ajifola-git-training`.
Choose public or private visibility.
Create the repository.
If you already have a local repository with commits, avoid initializing the GitHub repository with a second README unless you know how you will reconcile the two histories.
2. Connect the local repository to GitHub
Use the URL of your own GitHub repository:
```powershell
git remote add origin https://github.com/Ajifola/ajifola-git-training.git
```
`origin` is the conventional name for the primary remote.
Check the remote:
```powershell
git remote -v
```
3. Push the branch
```powershell
git push -u origin main
```
`push` sends local commits to the remote repository.
`origin` identifies the remote.
`main` identifies the branch.
`-u` sets the upstream relationship so later pushes can usually use `git push`.
Checkpoint: Open the repository on GitHub and confirm that your files are visible.
---
Lesson 4 — Push, pull, and remote collaboration
Objective
Synchronise local work with the remote repository.
Push local commits
After editing, staging, and committing:
```powershell
git push
```
Fetch remote information
```powershell
git fetch origin
```
This downloads remote branch and commit information but does not merge it into your current branch.
Pull remote changes
```powershell
git pull origin main
```
`git pull` fetches and integrates changes from the specified remote branch. If you have conflicting local edits, Git may stop and ask you to resolve them.
Inspect remotes and branches
```powershell
git remote -v
git branch -a
```
`git branch -a` lists local and remote-tracking branches.
Checkpoint: Know the difference between `fetch` (download remote information) and `pull` (fetch and integrate).
---
Lesson 5 — Pull requests and code review
Objective
Propose changes for review before merging them into the main branch.
1. Create a feature branch
```powershell
git switch main
git pull origin main
git switch -c feature/update-description
```
Starting from an up-to-date `main` helps reduce avoidable conflicts.
2. Make and commit a change
Edit a file, then run:
```powershell
git status
git add README.md
git commit -m "Improve project description"
```
3. Push the feature branch
```powershell
git push -u origin feature/update-description
```
4. Open a pull request on GitHub
Open the repository on GitHub.
Select Compare & pull request (or open the Pull requests tab and create one).
Set the base branch to `main`.
Set the compare branch to `feature/update-description`.
Write a clear title and description.
Create the pull request.
5. Review and merge
Review the changed files and automated checks. Address feedback if needed. When the required checks and reviews pass, merge the pull request using the merge method allowed by the repository.
6. Synchronise local main
```powershell
git switch main
git pull origin main
```
Checkpoint: A pull request is a proposal to merge changes; creating one does not itself merge the code.
---
Lesson 6 — GitHub Actions and continuous integration
Objective
Automatically run tests when code is pushed or a pull request is opened.
GitHub Actions runs workflows defined in YAML files inside `.github/workflows/`.
1. Create the workflow directory
From the repository root:
```powershell
New-Item -ItemType Directory -Force .github/workflows
```
2. Create a workflow file
Create `.github/workflows/python-test.yml` and add:
```yaml
name: Ajifola Python CI

on:
  push:
    branches: [main]
  pull_request:
    branches: [main]

jobs:
  test:
    name: Run Python Tests
    runs-on: ubuntu-latest

    steps:
      - name: Check out repository
        uses: actions/checkout@v4

      - name: Set up Python
        uses: actions/setup-python@v5
        with:
          python-version: '3.12'

      - name: Install dependencies
        run: python -m pip install -r requirements.txt pytest

      - name: Run tests
        run: python -m pytest -v
```
3. Understand the workflow
`name` gives the workflow a readable name.
`on` defines the events that trigger it.
`push` runs when code is pushed to `main`.
`pull_request` runs when a pull request targets `main`.
`jobs` contains the work to execute.
`runs-on` selects the runner environment.
`steps` are executed in order.
`actions/checkout` checks out repository code.
`actions/setup-python` installs/selects the Python version.
`pip install` installs project dependencies and pytest.
`pytest` runs the automated tests.
4. Add a minimal Python test (practice example)
If your project uses pytest, create a test such as `tests/test_example.py`:
```python
def test_basic_example():
    assert 2 + 2 == 4
```
The repository's actual tests should test the application, not just arithmetic. This small example demonstrates the test-runner format.
5. Commit and push
```powershell
git add .github/workflows/python-test.yml tests
git commit -m "Add Python CI workflow"
git push
```
Open GitHub → Actions and inspect the run. A green check means the workflow completed successfully; open the run to inspect individual steps.
Checkpoint: A CI workflow tests proposed changes automatically. It does not, by itself, deploy the application.
---
Lesson 7 — Feature-branch workflow practice
Objective
Combine branching, commits, pushing, pull requests, checks, and merging into one repeatable workflow.
Use this sequence for a normal change:
```powershell
git switch main
git pull origin main
git switch -c feature/my-change
```
Make the change, then:
```powershell
git status
git diff
git add .
git diff --cached
git commit -m "Describe the change"
git push -u origin feature/my-change
```
On GitHub:
Open a pull request from the feature branch into `main`.
Read the diff.
Wait for required checks.
Resolve review comments if any.
Merge when the repository's rules allow it.
Back in PowerShell:
```powershell
git switch main
git pull origin main
git branch -d feature/my-change
```
Replace `feature/my-change` and the commit message with names appropriate to your work.
Why this workflow matters: It keeps unfinished work separate, makes changes reviewable, and gives automated checks a chance to catch problems before they reach `main`.
---
Lesson 8 — Pull request rules and branch protection
Objective
Protect important branches by requiring changes to pass through a controlled review process.
GitHub repository rules and settings change over time, so labels may differ slightly in the interface.
Configure a rule for main
In your GitHub repository:
Open Settings.
Find Rules → Rulesets (or the branch protection settings available to your repository).
Create a ruleset for the `main` branch.
Enable the rule requiring a pull request before merging.
Where appropriate, require status checks to pass.
Save the ruleset.
Required status checks
A required status check must match the check context reported by GitHub Actions. Select the actual check from the GitHub interface after a workflow has run. Do not guess the full check name: the displayed job name may be the required context.
In this training repository, the required check was configured using the job name:
```text
Ajifola Test Suite
```
The check was selected from GitHub Actions in the ruleset interface. If GitHub reports a check as “Expected” even though a similar check is green, compare the exact required context with the check name reported by the workflow.
Test the rule
Create a feature branch.
Make a small change and push it.
Open a pull request into `main`.
Confirm the checks run.
Confirm GitHub prevents direct or unapproved merging when the configured rules require a pull request or checks.
Checkpoint: Branch protection is enforced by GitHub settings; it is not created merely by writing a YAML workflow.
---
Lesson 9 — Releases and semantic versioning
Objective
Understand how to label stable project versions and publish release notes.
Semantic versioning
A version such as `1.2.3` has three parts:
MAJOR (`1`): incompatible or breaking changes.
MINOR (`2`): new backward-compatible functionality.
PATCH (`3`): backward-compatible fixes.
Examples:
`1.0.0` — first stable release.
`1.1.0` — adds a backward-compatible feature.
`1.1.1` — fixes a bug without changing the public interface.
A workflow-only change does not automatically require an application version change. Version the application according to the changes users experience.
Create a Git tag
After deciding that a commit is a release:
```powershell
git tag -a v1.0.0 -m "Ajifola Git Training v1.0.0"
git push origin v1.0.0
```
`tag -a` creates an annotated tag.
`-m` adds the tag message.
`push origin v1.0.0` publishes the tag.
Inspect tags:
```powershell
git tag
git show v1.0.0
```
Create a GitHub Release
Open the repository on GitHub.
Go to Releases.
Choose Draft a new release.
Select the tag.
Add a release title and notes describing what changed.
Publish the release when ready.
Checkpoint: A Git tag identifies a point in history. A GitHub Release adds a human-readable published release around a tag.
---
Lesson 10 — Advanced Git tools
Objective
Learn tools for temporarily saving work, applying individual commits, and reorganising local history.
1. Git stash
Use stash when you need to set aside uncommitted changes temporarily:
```powershell
git stash push -m "Work in progress"
git stash list
git stash pop
```
`stash push` saves tracked working changes and restores a clean working tree.
`stash list` shows saved stashes.
`stash pop` reapplies the latest stash and removes it from the stash list if successful.
Untracked files are not included by default. To include them:
```powershell
git stash push -u -m "Include untracked files"
```
2. Cherry-pick
Cherry-pick applies the change introduced by a particular commit onto the current branch:
```powershell
git switch main
git cherry-pick <commit-id>
```
Replace `<commit-id>` with a real commit hash from `git log --oneline`.
If conflicts occur, resolve them, stage the files, and continue:
```powershell
git add .
git cherry-pick --continue
```
To abandon the cherry-pick:
```powershell
git cherry-pick --abort
```
3. Rebase
Rebase replays commits onto another base commit. It can make a feature branch's history easier to follow.
```powershell
git switch feature/my-change
git fetch origin
git rebase origin/main
```
If conflicts occur, resolve them and run:
```powershell
git add .
git rebase --continue
```
To stop and return to the state before the rebase:
```powershell
git rebase --abort
```
Important: Rebase rewrites commit history. Avoid rebasing commits that other people are already using unless the team has agreed on that workflow. Do not force-push shared branches casually.
4. Inspect history and recover references
```powershell
git show <commit-id>
git reflog
```
`git show` displays details of a commit or other Git object. `git reflog` records recent movements of local references such as `HEAD`, which can help locate commits after a mistaken reset or branch change.
Checkpoint: Know when to use stash (temporarily set aside work), cherry-pick (apply a specific commit), and rebase (replay commits on a new base).
---
Lesson 11 — GitHub repository security
Objective
Reduce the risk of exposing secrets or allowing unsafe changes.
Security practices
Never commit passwords, API keys, private keys, or deployment secrets.
Keep local environment files such as `.env` out of Git.
Use GitHub Actions secrets for sensitive workflow values.
Give workflows only the permissions they need.
Review third-party actions before using them.
Protect the default branch with pull requests and checks.
Example `.gitignore`
Add suitable entries to `.gitignore`:
```gitignore
.env
.venv/
venv/
__pycache__/
.pytest_cache/
*.py[cod]
```
This tells Git to ignore matching untracked files. It does not remove a file that is already tracked. If a secret was committed, removing it in a later commit does not make the exposed secret safe: revoke or rotate it and follow the repository's secret-removal process.
Least-privilege workflow permissions
A workflow can declare permissions explicitly:
```yaml
permissions:
  contents: read
```
This grants read access to repository contents for the workflow token and avoids relying on broader default permissions for that workflow.
Store secrets in GitHub
For a deployment secret:
Open the repository's Settings.
Open Secrets and variables → Actions.
Add a new repository secret (or an environment secret when it should only be available to a protected environment).
Enter the secret name and value in GitHub.
Reference it in a workflow using the `secrets` context.
Never paste the actual secret into a README, source file, screenshot, or public issue.
Checkpoint: `.gitignore` helps prevent accidental tracking; GitHub Secrets safely supplies sensitive values to authorised workflows.
---
Lesson 12 — GitHub Projects
Objective
Use GitHub Projects to organise work and track progress.
Practical setup
Open GitHub and create a Project.
Choose a table or board layout.
Add work items such as issues or draft tasks.
Add fields useful to the project, such as Status, Priority, and Iteration.
Group or filter items to see what needs attention.
Link issues and pull requests to the work items where appropriate.
Example task board
Task	Status
Create repository README	Done
Add Python tests	Done
Configure CI workflow	Done
Protect main branch	Done
Configure production deployment approval	In progress until approval is completed
Use the statuses that match the actual state of your own project. A project board helps track work; it does not itself execute code or deploy an application.
---
Lesson 13 — Project automation
Objective
Reduce repetitive project-management work with GitHub's built-in automation.
Examples include:
Automatically adding repository issues or pull requests to a Project.
Updating a work item's status when a pull request is opened or merged.
Using issue templates to collect consistent information.
Using pull request templates to guide reviewers.
Example pull request template
Create `.github/pull_request_template.md`:
```markdown
## What changed?

Describe the change.

## Why was this change needed?

Explain the reason.

## How was it tested?

List the tests or checks performed.

## Checklist

- [ ] I reviewed my changes.
- [ ] I ran the relevant tests.
- [ ] I updated documentation where necessary.
```
Commit and push the template:
```powershell
git add .github/pull_request_template.md
git commit -m "Add pull request template"
git push
```
GitHub can then use this template when a new pull request is opened.
---
Lesson 14 — Advanced GitHub Actions workflow
Objective
Build on basic CI by controlling workflow triggers, job dependencies, permissions, and overlapping runs.
1. Add manual workflow execution
In a workflow's trigger section:
```yaml
on:
  push:
    branches: [main]
  pull_request:
    branches: [main]
  workflow_dispatch:
```
`workflow_dispatch` allows an authorised user to start the workflow manually from the GitHub Actions interface.
2. Set minimum permissions
```yaml
permissions:
  contents: read
```
Explicit permissions make the workflow's access easier to understand and audit.
3. Understand job dependencies
```yaml
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - name: Run tests
        run: echo "Run the test commands here"

  deploy:
    needs: test
    runs-on: ubuntu-latest
    steps:
      - name: Deploy
        run: echo "Run the deployment command here"
```
`needs: test` means the deploy job waits for the `test` job to succeed. The `echo` commands above are teaching placeholders, not real test or deployment steps.
4. Prevent duplicate in-progress runs
```yaml
concurrency:
  group: ${{ github.workflow }}-${{ github.ref }}
  cancel-in-progress: true
```
This groups runs by workflow and Git reference. When a new run enters the same group, GitHub can cancel the previous in-progress run.
Trade-off: Workflow-level concurrency can affect every job in that workflow, including a deployment. A new run may cancel an older run that is deploying. For workflows where deployments must not be interrupted, design concurrency at the job level or use a deployment strategy that serialises production deployments.
5. Commit the workflow update
Use a feature branch and pull request, rather than bypassing the repository's review rules:
```powershell
git switch main
git pull origin main
git switch -c feature/advanced-actions
git add .github/workflows/python-test.yml
git commit -m "Improve GitHub Actions workflow"
git push -u origin feature/advanced-actions
```
Open a pull request, inspect its checks, and merge when the rules are satisfied.
---
Lesson 15 — Protected production deployment
Objective
Deploy the application to Render only after automated tests pass and an authorised reviewer approves the production deployment.
This lesson combines GitHub Actions, GitHub Environments, GitHub Secrets, branch protection, and a Render deploy hook.
Architecture
A developer pushes to `main` after the pull request is merged.
GitHub Actions checks out the code and runs Python tests.
The deploy job waits for the test job.
GitHub pauses the deploy job for production environment approval.
After approval, the workflow sends a request to the Render deploy hook.
Render starts a deployment.
A workflow being green at the test stage does not mean production has deployed. The deployment job must also be approved and complete successfully.
Part A — Prepare the Render service
Create or open your Render Web Service connected to the GitHub repository.
Confirm the service builds and runs successfully.
For the Flask training application, the commands used were:
Build command:
```bash
pip install -r requirements.txt
```
Start command:
```bash
gunicorn app:app
```
These commands assume the Flask application object is named `app` in `app.py` and that Gunicorn is included in the project's dependencies.
In the Render service settings, locate the deploy-hook option and create a deploy hook.
Treat the generated URL as a secret. Do not put it in source code or documentation.
Render's dashboard labels can change; use the current service settings to locate the deploy-hook feature.
Part B — Create a protected GitHub Environment
Open the GitHub repository.
Select Settings.
Find Environments.
Create an environment named:
```text
production
```
Configure deployment branch restrictions so only `main` can deploy.
Enable required reviewers and add the authorised reviewer(s).
Save the environment protection settings.
The environment approval gate means a deployment job that references `production` pauses until the required approval is provided.
Part C — Add the Render deploy hook as a GitHub secret
In repository Settings, open Secrets and variables → Actions.
Create a secret named:
```text
RENDER_DEPLOY_HOOK_URL
```
Paste the deploy-hook URL from Render into the secret value.
Save it.
The secret name is safe to document. The secret value must remain private.
Part D — Configure the workflow
The completed training workflow in `.github/workflows/python-test.yml` was:
```yaml
name: Ajifola Python CI/CD

on:
  push:
    branches: [main]
  pull_request:
    branches: [main]
  workflow_dispatch:

concurrency:
  group: ${{ github.workflow }}-${{ github.ref }}
  cancel-in-progress: true

permissions:
  contents: read

jobs:
  test:
    name: Ajifola Test Suite
    runs-on: ubuntu-latest

    steps:
      - name: Get repository code
        uses: actions/checkout@v4

      - name: Set up Python
        uses: actions/setup-python@v5
        with:
          python-version: '3.12'

      - name: Install dependencies
        run: python -m pip install -r requirements.txt pytest

      - name: Run automated tests
        run: python -m pytest -v

  deploy:
    name: Deploy to Render
    runs-on: ubuntu-latest
    environment: production
    needs: test
    if: github.event_name == 'push' && github.ref == 'refs/heads/main'

    steps:
      - name: Deploy application
        run: curl --fail --silent --show-error --request POST "$RENDER_DEPLOY_HOOK_URL"
        env:
          RENDER_DEPLOY_HOOK_URL: ${{ secrets.RENDER_DEPLOY_HOOK_URL }}
```
Part E — Understand the important deployment settings
The deployment environment
```yaml
environment: production
```
Associates the deploy job with the GitHub Environment named `production`. GitHub applies that environment's protection rules and makes its environment secrets available to the job.
Wait for tests
```yaml
needs: test
```
The deploy job cannot start until the `test` job succeeds.
Deploy only from main push events
```yaml
if: github.event_name == 'push' && github.ref == 'refs/heads/main'
```
This prevents the deployment job from running for pull-request events or other branches. The workflow can still run tests on pull requests.
Use the secret
```yaml
env:
  RENDER_DEPLOY_HOOK_URL: ${{ secrets.RENDER_DEPLOY_HOOK_URL }}
```
Passes the stored secret into the step as an environment variable. The secret value is not hardcoded into the workflow.
Send the deployment request
```bash
curl --fail --silent --show-error --request POST "$RENDER_DEPLOY_HOOK_URL"
```
Sends an HTTP POST request to the deploy hook. `--fail` makes curl return a failure for HTTP error responses; `--silent` suppresses the progress meter; `--show-error` still displays an error message.
Part F — Commit the workflow safely
Create a feature branch:
```powershell
git switch main
git pull origin main
git switch -c feature/production-deployment
```
Stage and commit the workflow:
```powershell
git add .github/workflows/python-test.yml
git commit -m "Add protected Render deployment"
git push -u origin feature/production-deployment
```
Then:
Open a pull request into `main`.
Wait for the test check.
Review the workflow changes.
Merge the pull request when the repository rules allow it.
Update your local `main`:
```powershell
git switch main
git pull origin main
```
Part G — Verify the deployment approval gate
Open GitHub → Actions.
Open the workflow run created by the push to `main`.
Confirm that the test job completes successfully.
Confirm that the deploy job waits for production approval.
Select Review deployments.
Review the environment and deployment, then approve only if you are authorised and ready.
After approval, confirm that the deploy job completes.
Open Render and inspect the deployment logs and service status.
Open the public service URL and check the application response.
Important: Do not record a deployment as successful until the deploy job and Render deployment both complete successfully. If approval is still pending, the deployment is waiting—not finished.
What this project demonstrated
CI runs automated tests.
CD can trigger a deployment after successful tests.
GitHub Environments can pause production deployments for approval.
GitHub Secrets can protect deployment credentials.
Branch protection and pull requests help control what reaches `main`.
Versioning note: Changing the CI/CD workflow does not automatically change the Flask application's `version` response. Update the application version when the application itself has a release-worthy change.
---
Troubleshooting guide
`git` is not recognised
Confirm Git is installed.
Close and reopen the terminal after installation.
Run:
```powershell
git --version
```
`fatal: not a git repository`
You are probably outside the project directory. Navigate to the folder containing the `.git` directory:
```powershell
cd C:\Users\USER\ajifola-git-training
git status
```
`nothing to commit`
Git has no staged changes to commit. Check:
```powershell
git status
git diff
```
If the change is intentional, stage it with `git add`.
Push is rejected
The remote may contain commits you do not have locally. Inspect the message, then usually update your branch before pushing:
```powershell
git pull --rebase origin main
```
Only use this command when you understand which branch you are updating. Resolve any conflicts before continuing.
Merge or rebase conflict
Open each conflicted file.
Choose the correct final content.
Remove conflict markers.
Stage the resolved files.
Continue or complete the operation as Git instructs.
For a rebase:
```powershell
git add .
git rebase --continue
```
To abandon the rebase:
```powershell
git rebase --abort
```
GitHub Actions check is marked `Expected`
The required check configured in the repository rules may not exactly match the check name reported by GitHub Actions.
Open the pull request's checks.
Identify the exact job/check context.
Open the ruleset and select the matching GitHub Actions check.
Avoid guessing a workflow-name prefix.
In this training repository, the correct required context was the job name `Ajifola Test Suite`.
Production deployment is waiting
A waiting deploy job may be paused for environment approval. Open the workflow run and inspect the deployment review request. Approve only when the deployment is expected and you are authorised.
Deployment hook fails
Confirm the GitHub secret name is exactly `RENDER_DEPLOY_HOOK_URL`.
Confirm the secret value is the current Render deploy-hook URL.
Do not print the secret in logs or paste it into chat.
Check the deploy step's error and Render's service logs.
---
Final practice checklist
Use this checklist to assess your skills:
[ ] I can explain the working directory, staging area, and repository.
[ ] I can initialise a repository and configure Git.
[ ] I can stage, commit, inspect, and compare changes.
[ ] I can create, switch, merge, and delete branches.
[ ] I can explain and resolve a merge conflict.
[ ] I can connect a local repository to GitHub.
[ ] I can push, fetch, and pull changes.
[ ] I can create and review a pull request.
[ ] I can configure a GitHub Actions CI workflow.
[ ] I can protect `main` with repository rules.
[ ] I can create tags and explain semantic versioning.
[ ] I can use stash, cherry-pick, rebase, and reflog safely.
[ ] I can keep secrets out of source control.
[ ] I can organise work with GitHub Projects and templates.
[ ] I can explain the difference between CI and CD.
[ ] I can configure an approval-gated production deployment.
Recommended learning method
For every new command or setting:
Read what it does.
Run it in a safe practice repository.
Inspect the output.
Check `git status`.
Review the commit history.
Write down what you learned and any error you resolved.
---
Project maintainer
Ajifola
Learn. Practise. Understand. Master Git.