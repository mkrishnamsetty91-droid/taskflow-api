# Handover: start here

This document is for any new agent (Claude or otherwise) or contributor taking over TaskFlow.

## 1. What this project is
TaskFlow is a task-management API (users, projects, tasks, comments) built as a learning project. The learner is building it to productionize their skills and to show SDET and backend work in job interviews.

## 2. Who you are working with
- Basic Python, MySQL, MongoDB, and CRUD. New to FastAPI, testing frameworks, Docker, CI/CD, and Azure.
- Works 3 hours a day in PyCharm on Windows (PowerShell).
- Prefers to type the code. Wants explanations and reviews, not finished code.

## 3. Current state
Last checkpoint: 2027-01-01 19:15
- Day 14 of 30 done (Week 3): PR #58 merged (`3fff671`), issue #23 closed. Day 15 (issue #24, projects, tasks and status filter) is next; it is the last day of Week 3.
- Code: users API in three layers; the running app uses `SqlUserRepository` (MySQL) via `get_session`; `UserService` depends on the `UserRepository` Protocol. Models in `src/taskflow/db/models.py` (naming convention on `Base`). 66 tests pass (users API tests run `[memory]` and `[mysql]`, rolled back per test); `ruff check .` and mypy clean.
- Schema: managed by Alembic. `alembic/env.py` reads `Settings().mysql_url` and `Base.metadata`; `alembic.ini` has no URL. Migration `1d01bd28736b` (users, projects, tasks) is applied; `alembic current` = `1d01bd28736b (head)`. New schema change: change the models, `alembic revision --autogenerate -m "..."`, review the file, `alembic upgrade head`. `db/schema.sql` is reference only (keep/delete decided before the cloud deploy); `db/setup.sql` creates the database and user as root.
- MySQL 8.0.45 local: database `taskflow`, user `taskflow_app` (rights on `taskflow.*` only). Claude's CLI access: login path `taskflow` via `"C:/Program Files/MySQL/MySQL Server 8.0/bin/mysql.exe" --login-path=taskflow taskflow`. Claude never sees the password; never read or print `.env`.
- Wrap-up branch `docs/day-14-wrap-up`: PLAN.md (Day 14 ticked, Day log, backlog), tracker row 14 DONE, this file.
- Working agreement: the learner attempts each step first. Explain in plain words, one idea at a time, no extras unless asked. PR link to Claude before merging (and use Claude's PR title). Run `git branch --show-current` before every commit.
- Public docs (PLAN.md, tracker.csv, this file) record what was built and learned, not the learner's answers or how they went.

## 4. Next action
1. Day 15 (issue #24): from updated `main`, `git switch -c feat/day-15-projects-tasks`.
2. Start with a plain-words explanation of the goal: projects and tasks endpoints, the foreign key, and `GET /tasks?status=todo` (invalid status gives 422).
3. Follow the users pattern the learner already knows (schema, repository, service, router, tests), one layer at a time; keep Day 15 small and say so in the Day log if scope is cut.
4. Still planned in Week 3: users `PATCH` 200 and `DELETE` 204 (carried from Week 2). Week 3 pace check at the end of Day 15.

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
