# Handover: start here

This document is for any new agent (Claude or otherwise) or contributor taking over TaskFlow.

## 1. What this project is
TaskFlow is a task-management API (users, projects, tasks, comments) built as a learning project. The learner is building it to productionize their skills and to show SDET and backend work in job interviews.

## 2. Who you are working with
- Basic Python, MySQL, MongoDB, and CRUD. New to FastAPI, testing frameworks, Docker, CI/CD, and Azure.
- Works 3 hours a day in PyCharm on Windows (PowerShell).
- Prefers to type the code. Wants explanations and reviews, not finished code.

## 3. Current state
Last checkpoint: 2027-01-01 23:52
- The learner asked Claude (Jan 1) to complete Days 17, 18 and 19 as three stacked PRs for review; the learner reviews and merges them in order (17, then 18, then 19).
- Day 17 of 30 done on `feat/day-17-mongo-repository` (issue #26): PyMongo comment and activity repositories + in-memory fakes; `Comment.id`/`Activity.id` are `str`; tests on `taskflow_test`; 102 tests pass; `ruff check .` and mypy clean.
- Day 18 of 30 done on `feat/day-18-db-config` (issue #27), stacked on Day 17: `db/mongo.py` (shared `mongo_client`, `get_database`), `get_mongo_database` dependency, `GET /health/ready` (503 if MySQL or MongoDB is down), `.env.example` explained; 107 tests pass.
- Day 19 of 30 done on `feat/day-19-comments-endpoint` (issue #28), stacked on Day 18: `POST`/`GET /tasks/{id}/comments`, `GET /tasks/{id}/activity`, `CommentService`, `TaskRepository.get`; `[mysql]` API runs use MySQL plus MongoDB `taskflow_test`; 127 tests pass. PRs: #65 (Day 17), #66 (Day 18, base Day 17), Day 19 (base Day 18).
- API: users, projects, tasks (with `GET /tasks?status=`), three layers, stored in MySQL; schema by Alembic (`1d01bd28736b`). `client` fixture in `tests/conftest.py` runs API tests `[memory]`/`[mysql]`.
- MongoDB: Server 9.0 as Windows service `MongoDB`, `mongodb://localhost:27017`, no auth. `mongosh` 2.14.4 at `C:\Users\mkris\AppData\Local\Programs\mongosh\mongosh.exe`. Database `taskflow` has 4 practice comments; tests use `taskflow_test` (dropped after each test). `ecommerce_db` belongs to the learner: never touch it. From PowerShell 5.1, pass mongosh scripts with `--file`.
- MySQL 8.0.45 local: database `taskflow`, user `taskflow_app`. Claude's CLI access: login path `taskflow` via `"C:/Program Files/MySQL/MySQL Server 8.0/bin/mysql.exe" --login-path=taskflow taskflow`. Claude never sees the password; never read or print `.env`.
- Working agreement: the learner attempts each step first (except when they ask Claude to complete days, as for 17 to 19). Explain in plain words, one idea at a time. PR link to Claude before merging. Run `git branch --show-current` before every commit.
- Public docs (PLAN.md, tracker.csv, this file) record what was built and learned, not the learner's answers or how they went.

## 4. Next action
1. The learner reviews and merges #65, then #66, then the Day 19 PR. After each merge: rebase the next branch onto `main` and force-push that feature branch only, so its PR shows no conflicts.
2. Then Day 20 (issue #29): integration tests against real MySQL and MongoDB.
3. After the learner merges 17 to 19: walk through each day in plain words so the learner can explain it. Stacked PRs: after each squash merge, rebase the next branch onto `main` (`git rebase --onto origin/main <old base commit>`) and force-push that feature branch only. Week 4 also holds users `PATCH` 200 and `DELETE` 204 (carried).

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
