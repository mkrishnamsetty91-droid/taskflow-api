---
name: taskflow-git-workflow
description: Branch-and-pull-request workflow for TaskFlow. Never commit or push directly to main; every change reaches main through a pull request. Use before any git commit, push or merge, when starting a new piece of work, when the learner says "commit", "push", "open a PR" or "merge", or when a commit or push is blocked by the main-branch guard hook.
---

# Git workflow: branches and pull requests, never main

Rule: `main` only changes through a merged pull request on GitHub. No `git commit` on `main`, no `git push` to `main`.
A PreToolUse hook (`.claude/hooks/protect_main.py`) blocks Claude's own commits on `main` and pushes to `main`. This skill is the "how"; the hook is the safety net.

## 1. Start work on a branch
1. Check where you are: `git status` and `git branch --show-current`.
2. If on `main`, update it first: `git pull --ff-only origin main`.
3. Create a branch named `<type>/<short-topic>` using the commit types from CLAUDE.md, for example:
   - `feat/day-04-task-crud`, `test/task-404-cases`, `fix/due-date-validation`, `docs/handover-day-05`, `chore/ruff-config`
   - Command: `git switch -c feat/day-04-task-crud`
4. If changes were already made on `main` (not committed), that is fine: `git switch -c <branch>` carries them over. If a commit was already made on `main`, stop and tell the learner; fix it with `git branch <branch>` then `git reset --soft origin/main` only after they agree.

## 2. Commit on the branch
- Only when the learner asks (CLAUDE.md). One logical change per commit.
- Message style: `feat:`, `fix:`, `test:`, `docs:`, `chore:`.
- Before committing: run tests and lint if they exist (`pytest`, `ruff check .`). Never stage `.env` or other secrets.

## 3. Push the branch
- Only when the learner asks. Push the branch, never `main`: `git push -u origin <branch>`.
- If the sandbox blocks the push, give the learner the exact command to run in PyCharm's terminal.

## 4. Open the pull request
1. Run the `taskflow-code-review` skill on the branch diff (`git diff main...HEAD`) and fix real issues first.
2. Open the PR:
   - With GitHub CLI (`gh`, if installed): `gh pr create --base main --head <branch> --title "<commit-style title>" --body-file <file>`
   - Without `gh`: give the learner the link `https://github.com/mkrishnamsetty91-droid/taskflow-api/compare/main...<branch>?expand=1`
3. PR description template:
   ```
   ## What
   <one or two lines>

   ## Why
   <link to the PLAN.md day or backlog item>
   Closes #<day issue: Day N is issue #(N + 9)>

   ## How to test
   - pytest
   - <manual steps, e.g. curl or /docs>

   ## Checklist
   - [ ] Tests: happy path, 404, 422, 409 where relevant
   - [ ] No secrets committed
   - [ ] ruff and mypy pass
   ```

## 5. Merge and clean up
- The learner merges on GitHub (Claude never merges). Prefer "Squash and merge" so `main` keeps one commit per PR.
- Afterwards: `git switch main`, `git pull --ff-only origin main`, `git branch -d <branch>`.

## Interview angle
Ask the learner one "why" question, for example: "Why do teams protect `main` and require pull requests? What would CI on a PR catch that a local test run might miss?"

## Do not
- Commit on `main`, push to `main`, or use `--force` on `main`.
- Bypass the guard hook (for example with `git -c` tricks or by editing the hook) to get a change onto `main`.
- Merge the PR yourself.
