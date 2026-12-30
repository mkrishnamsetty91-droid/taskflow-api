# Handover: start here

This document is for any new agent (Claude or otherwise) or contributor taking over TaskFlow.

## 1. What this project is
TaskFlow is a task-management API (users, projects, tasks, comments) built as a learning project. The learner is building it to productionize their skills and to show SDET and backend work in job interviews.

## 2. Who you are working with
- Basic Python, MySQL, MongoDB, and CRUD. New to FastAPI, testing frameworks, Docker, CI/CD, and Azure.
- Works 3 hours a day in PyCharm on Windows (PowerShell).
- Prefers to type the code. Wants explanations and reviews, not finished code.

## 3. Current state
Last checkpoint: 2026-12-30 02:07
- Day 13 of 30 done (Week 3): PR #56 merged (`ee504e9`), issue #22 closed. Day 14 (issue #23, Alembic) is next.
- Code: users API in three layers. `UserService` depends on the `UserRepository` Protocol (`repositories/base.py`); the running app uses `SqlUserRepository` (`repositories/sql/users.py`) via `get_session` (one Session per request) in `api/dependencies.py`. In-memory repository kept for tests; email lookup is case-insensitive in both.
- Tests: 66 pass. `client` in `tests/conftest.py` is parametrized `[memory]`/`[mysql]`; `mysql_session` wraps each test in a transaction with `join_transaction_mode="create_savepoint"` and rolls back. `tests/integration/` has 2 session smoke tests. Every test needs `MYSQL_URL` (imports `Settings()`). `ruff check .` and mypy clean.
- MySQL 8.0.45 local: database `taskflow`, user `taskflow_app` (rights on `taskflow.*` only); tables from `db/schema.sql`, empty. Claude's CLI access: login path `taskflow` via `"C:/Program Files/MySQL/MySQL Server 8.0/bin/mysql.exe" --login-path=taskflow taskflow`. Claude never sees the password; never read or print `.env`.
- Wrap-up branch `docs/day-13-wrap-up`: PLAN.md (Day 13 ticked, Day log, 2 decisions, backlog), tracker row 13 DONE, this file.
- Working agreement for Week 3: the learner attempts each step first; Claude writes code only after an attempt. PR link to Claude before merging. Run `git branch --show-current` before every commit.
- Public docs (PLAN.md, tracker.csv, this file) record what was built and learned, not the learner's answers or how they went.

## 4. Next action
1. Day 14 (issue #23): from updated `main`, `git switch -c feat/day-14-alembic`.
2. Concept first: why migrations instead of re-running `db/schema.sql` (it is not re-runnable and has no history of changes)?
3. Add `alembic` to runtime dependencies; `alembic init`; `env.py` reads the URL from `Settings` (never put the password in `alembic.ini`) and uses `Base.metadata` from `taskflow.db.models`.
4. First migration creates users, projects, tasks; check it with `alembic upgrade head` on an empty database (the existing tables were created by `schema.sql`: decide whether to drop them first or `alembic stamp head`).
5. Still planned in Week 3: users `PATCH` 200 and `DELETE` 204; tasks filtered by status (Week 3 demo).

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
