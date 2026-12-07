# Handover: start here

This document is for any new agent (Claude or otherwise) or contributor taking over TaskFlow.

## 1. What this project is
TaskFlow is a task-management API (users, projects, tasks, comments) built as a learning project. The learner is building it to productionize their skills and to show SDET and backend work in job interviews.

## 2. Who you are working with
- Basic Python, MySQL, MongoDB, and CRUD. New to FastAPI, testing frameworks, Docker, CI/CD, and Azure.
- Works 3 hours a day in PyCharm on Windows (PowerShell).
- Prefers to type the code. Wants explanations and reviews, not finished code.

## 3. Current state (as of Dec 7, 2026)
- Day 1 of 30.
- GitHub repo `mkrishnamsetty91-droid/taskflow-api` exists.
- Local repo at `C:\Users\mkris\PycharmProjects\taskflow-api` has one commit (`4f6a39a`) with `.gitignore` and PyCharm's sample `main.py`.
- **Not yet pushed to GitHub.** The learner pushes from their PC. Agents in the cloud sandbox cannot push.
- No FastAPI code written yet.

## 4. Next action
1. Learner pushes the initial commit (`git push -u origin main`).
2. Replace PyCharm's `main.py` with the `/health` app described in PLAN.md (Day 1).
3. Add `pyproject.toml`, `src/taskflow/__init__.py`, and `tests/test_health.py`.
4. Run `pytest -v` and confirm one test passes.
5. Commit with `chore: scaffold TaskFlow API with health endpoint and first test`, push, and update PLAN.md.

## 5. How to work with the learner
- Use the hint ladder: concept, outline, hint, review. Full solutions only after an attempt.
- Ask "why" to confirm understanding. Keep answers short enough to act on.
- Use the skills in `.claude/skills/` for the day's routine, code review, and tests.
- Stay within the current day's scope. Put new ideas in the backlog in PLAN.md.

## 6. Open decisions
- Repo name: keep `taskflow-api` (current) or rename to `taskflow-api-sdet` (the original plan name).
- Reminder: a daily scheduled reminder is set for weekdays at 9:00 AM ET, push notification. It runs in the cloud and cannot see the learner's files.

## 7. Files to read, in order
1. `CLAUDE.md`: rules for agents
2. `PLAN.md`: plan and status
3. `docs/LEARNING_GOALS.md` and `docs/PRODUCTION_GOALS.md`: what "done" means
4. `docs/ARCHITECTURE.md`: layers and data model
5. `docs/TEST_STRATEGY.md`: test layers
6. `docs/tracker.csv`: daily status

## 8. Commands
```powershell
cd C:\Users\mkris\PycharmProjects\taskflow-api
.\.venv\Scripts\Activate.ps1
pip install -e ".[dev]"
pytest -v
uvicorn taskflow.main:app --reload --app-dir src
git status
```
