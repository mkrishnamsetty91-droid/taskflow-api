# Handover: start here

This document is for any new agent (Claude or otherwise) or contributor taking over TaskFlow.

## 1. What this project is
TaskFlow is a task-management API (users, projects, tasks, comments) built as a learning project. The learner is building it to productionize their skills and to show SDET and backend work in job interviews.

## 2. Who you are working with
- Basic Python, MySQL, MongoDB, and CRUD. New to FastAPI, testing frameworks, Docker, CI/CD, and Azure.
- Works 3 hours a day in PyCharm on Windows (PowerShell).
- Prefers to type the code. Wants explanations and reviews, not finished code.

## 3. Current state
Last checkpoint: 2026-12-26 16:45
- Day 7 of 30 done (Week 2): PR #43 squash-merged, issue #16 closed. `main` is at `143eeeb`; local feature branch deleted.
- Code now: `schemas/users.py` with `UserCreate` (`name` 3-100 chars, `email: EmailStr`) and `UserRead` (`id`, `name`, `email`, `created_at`); `api/users.py` `GET /users` returns `list[UserRead]` (still `[]`). 39 tests pass; ruff check and mypy clean (`ruff format --check` not clean on older files: backlog).
- Wrap-up branch `docs/day-07-wrap-up`: PLAN.md (Day 7 ticked, Day log, decision log, backlog), tracker row 7 DONE, this file. Drafted by Claude; learner reviews, commits and opens the PR.
- Process rule (agreed after PR #43): learner opens the PR, sends the link, Claude checks it, then the learner merges.
- Pace: Green on delivery, why-answers still need support. Holidays Dec 24 to Jan 1 are not plan days. Week 2 Friday demo: users CRUD in `/docs` with 201/404/409/422.
- Open why-questions: Field limits on `UserCreate` but not `UserRead` (who produces each?); mypy vs dict in own words; `pydantic[email]` in `dependencies` vs `dev`; one parametrized test vs five; Day 6 (why routers do not import `main`); 5 Week 1 review questions.

## 4. Next action
1. Start Day 8 (issue #17): `git switch main`, `git pull --ff-only origin main`, `git switch -c feat/day-08-user-crud`. Ask the open Field-limits question first.
2. Day 8 scope: in-memory user store; `POST /users` (201, 409 on duplicate email, 422 on bad body) and `GET /users/{id}` (200, 404); `GET /users` lists stored users. Layers: router, then service, then in-memory repository (no storage in the router).
3. Tests for each: happy path, 404, 409, 422 (the 422 test is the Day 7 daily check over HTTP).
4. PR with `Closes #17`; Claude checks before the learner merges.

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
