# Handover: start here

This document is for any new agent (Claude or otherwise) or contributor taking over TaskFlow.

## 1. What this project is
TaskFlow is a task-management API (users, projects, tasks, comments) built as a learning project. The learner is building it to productionize their skills and to show SDET and backend work in job interviews.

## 2. Who you are working with
- Basic Python, MySQL, MongoDB, and CRUD. New to FastAPI, testing frameworks, Docker, CI/CD, and Azure.
- Works 3 hours a day in PyCharm on Windows (PowerShell).
- Prefers to type the code. Wants explanations and reviews, not finished code.

## 3. Current state
Last checkpoint: 2027-01-01 23:31
- Day 16 of 30 done (Week 4): PR #63 merged (`2282f45`), issue #25 closed. Day 17 (issue #26, Mongo repository for comments) is next.
- API: users, projects, tasks (with `GET /tasks?status=`), three layers, stored in MySQL; schema by Alembic (`1d01bd28736b`). 90 tests pass (`[memory]`/`[mysql]`); `ruff check .` and mypy clean; 4 older test files still need `ruff format` (backlog).
- MongoDB: Server 9.0 runs as the Windows service `MongoDB` on `mongodb://localhost:27017` (no auth). `mongosh` 2.14.4 at `C:\Users\mkris\AppData\Local\Programs\mongosh\mongosh.exe` (on the user PATH; PyCharm needed a restart to find it). Database `taskflow`, collection `comments` with 4 practice documents (`task_id`, `author_id`, `text`, optional `edited`). Shape in `docs/mongo-comments.md`. Another local database, `ecommerce_db`, belongs to the learner: do not touch it. From PowerShell 5.1, pass mongosh scripts with `--file` (inline `--eval` loses double quotes).
- MySQL 8.0.45 local: database `taskflow`, user `taskflow_app`. Claude's CLI access: login path `taskflow` via `"C:/Program Files/MySQL/MySQL Server 8.0/bin/mysql.exe" --login-path=taskflow taskflow`. Claude never sees the password; never read or print `.env`.
- Wrap-up branch `docs/day-16-wrap-up`: PLAN.md (Day 16 ticked, Day log), tracker row 16 DONE, this file.
- Working agreement: the learner attempts each step first. Explain in plain words, one idea at a time, no extras unless asked. PR link to Claude before merging (and use Claude's PR title). Run `git branch --show-current` before every commit.
- Public docs (PLAN.md, tracker.csv, this file) record what was built and learned, not the learner's answers or how they went.

## 4. Next action
1. Day 17 (issue #26): from updated `main`, `git switch -c feat/day-17-mongo-repository`. Plain-words start: PyMongo is to MongoDB what SQLAlchemy is to MySQL.
2. Add `pymongo` to runtime dependencies; a `CommentRepository` Protocol (same style as the SQL ones), an in-memory fake and a Mongo implementation using `Settings.mongo_url` and `mongo_db`; unit tests with the in-memory fake. Keep "activity" out unless time allows, and say so in the Day log.
3. Remember: MongoDB has no foreign keys, so the service must check the task exists (later, when comments get an endpoint).
4. Week 4 also holds users `PATCH` 200 and `DELETE` 204 (carried from Week 3).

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
