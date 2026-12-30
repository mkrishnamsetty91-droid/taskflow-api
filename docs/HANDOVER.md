# Handover: start here

This document is for any new agent (Claude or otherwise) or contributor taking over TaskFlow.

## 1. What this project is
TaskFlow is a task-management API (users, projects, tasks, comments) built as a learning project. The learner is building it to productionize their skills and to show SDET and backend work in job interviews.

## 2. Who you are working with
- Basic Python, MySQL, MongoDB, and CRUD. New to FastAPI, testing frameworks, Docker, CI/CD, and Azure.
- Works 3 hours a day in PyCharm on Windows (PowerShell).
- Prefers to type the code. Wants explanations and reviews, not finished code.

## 3. Current state
Last checkpoint: 2026-12-30 01:39
- Day 12 of 30 done (Week 3): PR #54 merged (`2d90304`), issue #21 closed. Day 13 (issue #22, SQL repositories) is next.
- Code: users API in three layers with `Depends`, still on in-memory storage. `src/taskflow/db/models.py` (`Base`, `UserModel`, `ProjectModel`, `TaskModel`, mirroring `db/schema.sql`) and `src/taskflow/db/session.py` (`engine` from `settings.mysql_url`, `pool_pre_ping=True`; `SessionLocal`). 52 tests pass (2 in `tests/integration/` hit real MySQL); `ruff check .` and mypy clean.
- MySQL 8.0.45 local: database `taskflow`, user `taskflow_app` (rights on `taskflow.*` only); tables `users`, `projects`, `tasks` exist and are empty. `.env` `MYSQL_URL` works (verified by the smoke tests). Claude's CLI access: login path `taskflow` via `"C:/Program Files/MySQL/MySQL Server 8.0/bin/mysql.exe" --login-path=taskflow taskflow`. Claude never sees the password; never read or print `.env`.
- Wrap-up branch `docs/day-12-wrap-up`: PLAN.md (Day 12 ticked, Day log, CI backlog note), tracker row 12 DONE, this file.
- Working agreement for Week 3: the learner attempts each step first; Claude writes code only after an attempt. PR link to Claude before merging. Run `git branch --show-current` before every commit.
- Public docs (PLAN.md, tracker.csv, this file) record what was built and learned, not the learner's answers or how they went.

## 4. Next action
1. Day 13 (issue #22): from updated `main`, `git switch -c feat/day-13-sql-repositories`.
2. Concept first: why keep SQLAlchemy models separate from the domain dataclasses (open from Day 12's issue); the SQL repository converts `UserModel` to `User`.
3. `SqlUserRepository` with the same methods as `InMemoryUserRepository` (`add`, `get`, `get_by_email`, `list_all`) using a `Session`; wire it through `get_user_repository`; run the users API tests against MySQL with clean data per test.
4. Decide entity equality (all fields vs `id`), listed in the issue and backlog. Note: MySQL `UNIQUE` email is case-insensitive; the in-memory repository is not.
5. Still planned in Week 3: users `PATCH` 200 and `DELETE` 204; Alembic on Day 14 (`db/schema.sql` is not re-runnable).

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
