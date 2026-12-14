# Handover: start here

This document is for any new agent (Claude or otherwise) or contributor taking over TaskFlow.

## 1. What this project is
TaskFlow is a task-management API (users, projects, tasks, comments) built as a learning project. The learner is building it to productionize their skills and to show SDET and backend work in job interviews.

## 2. Who you are working with
- Basic Python, MySQL, MongoDB, and CRUD. New to FastAPI, testing frameworks, Docker, CI/CD, and Azure.
- Works 3 hours a day in PyCharm on Windows (PowerShell).
- Prefers to type the code. Wants explanations and reviews, not finished code.

## 3. Current state
Last checkpoint: 2026-12-14 17:56
- Day 5 of 30 next. Days 1 to 4 done and merged (PRs #1 to #6); one day ahead of plan (Green).
- On `main`: `src/taskflow/main.py` (`GET /health`), `domain.py` (`TaskStatus` StrEnum + frozen `User`, `Project`, `Task`, `Comment`), `config.py` (`Settings(BaseSettings)`: required `mysql_url`, `mongo_url`; defaults `mongo_db="taskflow"`, `log_level="INFO"`), `.env.example`. 11 tests pass; ruff clean except PLW1510 in the hook; mypy (with `pydantic.mypy` plugin) clean.
- Local `.env` exists (git-ignored, local dev values only). Tests use `Settings(_env_file=None)` + `monkeypatch`.
- Workflow: branch + PR only (`protect_main.py` hook). `main` requires 1 review; the learner merges with admin bypass + squash. `gh` CLI is installed and logged in.
- Learner habits to reinforce: check `(.venv)` and use `python -m pip`; verify commits with `git log --oneline -1`; cut branches from updated `main`.
- Known gap: `docs/tracker.csv` goals for Days 2 to 6 do not match PLAN.md. PLAN.md is the source of truth.

## 4. Next action
1. Start Day 5 on a branch from updated `main` (e.g. `test/day-05-domain-rules`): unit tests for domain rules, 10+ tests.
2. Include the deferred parametrized test: each `TaskStatus` member equals its plain string (`TaskStatus.TODO == "todo"`).
3. Week 1 review and pace check: walk through Days 1 to 4; re-ask the shaky why-questions (StrEnum vs Enum; `.env` is local-only, production uses real env vars; `def` vs `async def`).
4. Optional chores in the PLAN.md backlog: PLW1510 in the hook; `httpx2` vs `httpx`.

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
