# Handover: start here

This document is for any new agent (Claude or otherwise) or contributor taking over TaskFlow.

## 1. What this project is
TaskFlow is a task-management API (users, projects, tasks, comments) built as a learning project. The learner is building it to productionize their skills and to show SDET and backend work in job interviews.

## 2. Who you are working with
- Basic Python, MySQL, MongoDB, and CRUD. New to FastAPI, testing frameworks, Docker, CI/CD, and Azure.
- Works 3 hours a day in PyCharm on Windows (PowerShell).
- Prefers to type the code. Wants explanations and reviews, not finished code.

## 3. Current state
Last checkpoint: 2026-12-07 23:11
- Day 1 of 30.
- Done this session:
  - PR #1 (project setup) and PR #2 (branch-and-PR workflow skill + `protect_main.py` hook) merged to `main`.
  - `gh` CLI installed and logged in (this shell may need the full path `C:\Program Files\GitHub CLI\gh.exe`).
  - Branch `feat/day-01-health-endpoint` created; `pyproject.toml` (fastapi, uvicorn, dev: pytest, httpx2), `src/taskflow/`, `tests/` scaffolded; sample `main.py` deleted; `pip install -e ".[dev]"` works.
  - Learner wrote `GET /health` in `src/taskflow/main.py` and `test_health_returns_ok` in `tests/test_health.py`; `pytest -v` shows 1 passed.
- In progress (uncommitted, on `feat/day-01-health-endpoint`): last review fixes in both files:
  return type hints (`-> dict[str, str]`, `-> None`), delete the TODO comment blocks, 2 blank lines before top-level defs.
- Open "why" questions for the learner: plain `def` vs `async def`; risk of a shared module-level `TestClient`.

## 4. Next action
1. Learner applies the 3 review fixes in `src/taskflow/main.py` and `tests/test_health.py`, runs `pytest -v`, says "review".
2. Agent re-reviews, then commits on the branch: `feat: scaffold TaskFlow API with health endpoint and first test`.
3. Push the branch and open the PR with `gh pr create --base main` (template in the `taskflow-git-workflow` skill).
4. Learner squash-merges on GitHub; then `git switch main`, `git pull --ff-only`, delete the branch.
5. End of day: run `taskflow-daily-session` (tick Day 1 in PLAN.md, Day log, tracker.csv).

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
