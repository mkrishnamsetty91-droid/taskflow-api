# Handover: start here

This document is for any new agent (Claude or otherwise) or contributor taking over TaskFlow.

## 1. What this project is
TaskFlow is a task-management API (users, projects, tasks, comments) built as a learning project. The learner is building it to productionize their skills and to show SDET and backend work in job interviews.

## 2. Who you are working with
- Basic Python, MySQL, MongoDB, and CRUD. New to FastAPI, testing frameworks, Docker, CI/CD, and Azure.
- Works 3 hours a day in PyCharm on Windows (PowerShell).
- Prefers to type the code. Wants explanations and reviews, not finished code.

## 3. Current state
Last checkpoint: 2026-12-29 18:41
- Day 11 of 30 done (Week 3): PR #52 merged (`34b46e5`), issue #20 closed. Day 12 (issue #21, SQLAlchemy models) is next.
- App code unchanged: users API in three layers with `Depends`, in-memory storage; 50 tests pass; `ruff check .` and mypy clean.
- MySQL 8.0.45 local: database `taskflow` (`utf8mb4`, `utf8mb4_0900_ai_ci`); user `taskflow_app`@`localhost` with SELECT, INSERT, UPDATE, DELETE, CREATE, ALTER, DROP, INDEX, REFERENCES on `taskflow.*` only. Tables `users`, `projects`, `tasks` exist (empty), created from `db/schema.sql`. `db/setup.sql` recreates the database and user (run as root; placeholder password).
- Claude's DB access: login path `taskflow` (user `taskflow_app`) via `mysql_config_editor`; run `"C:/Program Files/MySQL/MySQL Server 8.0/bin/mysql.exe" --login-path=taskflow taskflow` (not on PATH). Claude never sees or handles the password. `.env` holds `MYSQL_URL` with the real password (git-ignored; never read or print it).
- Wrap-up branch `docs/day-11-wrap-up`: PLAN.md (Day 11 ticked, Day log), tracker row 11 DONE, this file.
- Working agreement for Week 3: the learner attempts each step first; Claude writes code only after an attempt. PR link to Claude before merging. Run `git branch --show-current` before every commit.
- Public docs (PLAN.md, tracker.csv, this file) record what was built and learned, not the learner's answers or how they went.

## 4. Next action
1. Day 12 (issue #21): from updated `main`, `git switch -c feat/day-12-sqlalchemy-models`.
2. Concept first (issue why-question): why keep SQLAlchemy models separate from the domain dataclasses?
3. Add `sqlalchemy` and a MySQL driver (`pymysql`, matching `mysql+pymysql://` in `.env.example`) to runtime dependencies; models with `Mapped` and `mapped_column` mirroring `db/schema.sql`; a session factory built from `Settings.mysql_url`; a smoke test that opens a session.
4. Note: `db/schema.sql` is not re-runnable (plain `CREATE TABLE`); Alembic takes over table changes on Day 14.
5. Still planned in Week 3: users update and delete (`PATCH` 200, `DELETE` 204), carried from Week 2.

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
