# Handover: start here

This document is for any new agent (Claude or otherwise) or contributor taking over TaskFlow.

## 1. What this project is
TaskFlow is a task-management API (users, projects, tasks, comments) built as a learning project. The learner is building it to productionize their skills and to show SDET and backend work in job interviews.

## 2. Who you are working with
- Basic Python, MySQL, MongoDB, and CRUD. New to FastAPI, testing frameworks, Docker, CI/CD, and Azure.
- Works 3 hours a day in PyCharm on Windows (PowerShell).
- Prefers to type the code. Wants explanations and reviews, not finished code.

## 3. Current state
Last checkpoint: 2026-12-08 13:50
- Day 2 of 30 (in progress: kickoff, no code yet).
- In progress: branch `docs/day-01-wrap-up` has uncommitted Day 1 wrap-up edits (PLAN.md, tracker.csv, this file); waiting for the learner's `docs:` commit message, then commit, push, PR.
- Day 2 concept check asked (what `@dataclass` does; `frozen=True`; why domain classes separate from Pydantic/SQLAlchemy); waiting for answers.
- Day 1 done: `pyproject.toml` (src layout), `src/taskflow/main.py` with `GET /health`, `tests/test_health.py` (1 passing), merged via PR #3.
- Workflow: never commit to `main`; branch + PR (`taskflow-git-workflow` skill, `protect_main.py` hook). `gh` CLI installed and logged in.
- PyCharm run config "TaskFlow API" runs uvicorn as a module (`taskflow.main:app --reload --app-dir src`).
- Open "why" questions for the learner: plain `def` vs `async def`; risk of a shared module-level `TestClient`; where `/docs` gets required fields from.
- Known gap: `docs/tracker.csv` goals for Days 2 to 6 do not match PLAN.md (tracker Day 6 = /health). PLAN.md is the source of truth.

## 4. Next action
1. Commit the wrap-up on `docs/day-01-wrap-up` with the learner's message, push, open the PR; learner merges.
2. `git switch main` and `git pull --ff-only`, then `git switch -c feat/day-02-domain-models`.
3. Day 2: review the learner's concept answers, agree on the file location (not yet in ARCHITECTURE.md), then the learner types `User`, `Project`, `Task`, `Comment` (type hints, `frozen=True`); hint ladder.
4. Open a PR at the end of the day.

## 5. How to work with the learner
- Use the hint ladder: concept, outline, hint, review. Full solutions only after an attempt.
- Ask "why" to confirm understanding. Keep answers short enough to act on.
- Use the skills in `.claude/skills/` for the day's routine, code review, and tests.
- Stay within the current day's scope. Put new ideas in the backlog in PLAN.md.

## 6. Open decisions
- Repo name: keep `taskflow-api` (current) or rename to `taskflow-api-sdet` (the original plan name).
- Reminder: a daily scheduled reminder is set for weekdays at 9:00 AM ET, push notification. It runs in the cloud and cannot see the learner's files.

## 7. Reference files (open only when the task needs them)
- `PLAN.md`: plan and status
- `docs/LEARNING_GOALS.md` and `docs/PRODUCTION_GOALS.md`: what "done" means
- `docs/ARCHITECTURE.md`: layers and data model
- `docs/TEST_STRATEGY.md`: test layers
- `docs/tracker.csv`: daily status

## 8. Commands
```powershell
cd C:\Users\mkris\PycharmProjects\taskflow-api
.\.venv\Scripts\Activate.ps1
pip install -e ".[dev]"
pytest -v
uvicorn taskflow.main:app --reload --app-dir src
git status
```
