# Handover: start here

This document is for any new agent (Claude or otherwise) or contributor taking over TaskFlow.

## 1. What this project is
TaskFlow is a task-management API (users, projects, tasks, comments) built as a learning project. The learner is building it to productionize their skills and to show SDET and backend work in job interviews.

## 2. Who you are working with
- Basic Python, MySQL, MongoDB, and CRUD. New to FastAPI, testing frameworks, Docker, CI/CD, and Azure.
- Works 3 hours a day in PyCharm on Windows (PowerShell).
- Prefers to type the code. Wants explanations and reviews, not finished code.

## 3. Current state
Last checkpoint: 2026-12-28 23:11
- Week 2 done: Day 10 of 30 done; PR #50 merged (`d4e521c`), issue #19 closed. Day 11 (Week 3, MySQL) is next, after a review session.
- Code now: router -> `UserService` -> `InMemoryUserRepository`, wired with `Depends` in `api/dependencies.py`; `POST /users` 201/409/422, `GET /users/{id}` 200/404/422, `GET /users`. `tests/conftest.py` `client` fixture gives each test a fresh repository. 50 tests pass; `ruff check .` and `mypy src tests` clean.
- Week 2 decisions (PLAN.md Decision log, Dec 28): Week 3 keeps its scope; users update and delete (`PATCH` 200, `DELETE` 204) moved into Week 3.
- Working agreement for Week 3: the learner attempts each step first; Claude writes code only after an attempt. PR link to Claude before merging. Run `git branch --show-current` before every commit.
- Public docs (PLAN.md, tracker.csv, this file) record what was built and learned, not the learner's answers or how they went.

## 4. Next action
1. Review session, no new code: the learner explains the users API through router, service and repository, the DI wiring and the test fixture, in their own words.
2. Learner demo: start uvicorn and walk through `/docs` (201, 409, 200, 404, 422).
3. Then Day 11 (issue #20): MySQL 8, `taskflow` database, app user (not root), DDL with foreign keys. Branch `feat/day-11-mysql-schema` from updated `main`.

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
