# Handover: start here

This document is for any new agent (Claude or otherwise) or contributor taking over TaskFlow.

## 1. What this project is
TaskFlow is a task-management API (users, projects, tasks, comments) built as a learning project. The learner is building it to productionize their skills and to show SDET and backend work in job interviews.

## 2. Who you are working with
- Basic Python, MySQL, MongoDB, and CRUD. New to FastAPI, testing frameworks, Docker, CI/CD, and Azure.
- Works 3 hours a day in PyCharm on Windows (PowerShell).
- Prefers to type the code. Wants explanations and reviews, not finished code.

## 3. Current state
Last checkpoint: 2027-01-01 21:49
- Day 15 of 30 done; Week 3 done. PR #61 merged (`6aa7664`), issue #24 closed (Part 1 was PR #60). Day 16 (issue #25, MongoDB in mongosh) is next: Week 4.
- API: users (`POST`, `GET /{id}`, `GET`), projects (`POST` 201/404 owner/422, `GET /{id}`), tasks (`POST` 201/404 project/422, optional `status` default `todo`; `GET /tasks?status=` filter, 422 unknown status). Each resource: schema, `...Repository` Protocol in `repositories/base.py`, memory + SQL repositories, service with the related-row rule, router in `api/`, providers in `api/dependencies.py`.
- Tests: 90 pass. `client` in `tests/conftest.py` swaps user, project and task storage together (`[memory]`/`[mysql]`, rolled back). `ruff check .` and mypy clean; 4 older test files still need `ruff format` (backlog).
- Schema: Alembic, migration `1d01bd28736b` applied (`alembic current` = head). New change: edit models, `alembic revision --autogenerate -m "..."`, review, `alembic upgrade head`. `db/schema.sql` reference only.
- MySQL 8.0.45 local: database `taskflow`, user `taskflow_app`. Claude's CLI access: login path `taskflow` via `"C:/Program Files/MySQL/MySQL Server 8.0/bin/mysql.exe" --login-path=taskflow taskflow`. Claude never sees the password; never read or print `.env`.
- Wrap-up branch `docs/day-15-wrap-up`: PLAN.md (Day 15 ticked, Day log, Week 3 pace check, carry to Week 4), tracker row 15 DONE, this file.
- Working agreement: the learner attempts each step first. Explain in plain words, one idea at a time, no extras unless asked. PR link to Claude before merging (and use Claude's PR title). Run `git branch --show-current` before every commit.
- Public docs (PLAN.md, tracker.csv, this file) record what was built and learned, not the learner's answers or how they went.

## 4. Next action
1. Day 16 (issue #25): from updated `main`, `git switch -c feat/day-16-mongo-shell`. Start with a plain-words explanation: what MongoDB is, how a document differs from a table row, and why comments go in Mongo.
2. Check MongoDB is installed and running (and `mongosh`), create the `taskflow` database, insert and query a few comments; save document shape notes in the repo.
3. Week 4 also holds users `PATCH` 200 and `DELETE` 204 (carried from Week 3).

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
