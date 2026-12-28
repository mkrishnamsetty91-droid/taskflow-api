# Handover: start here

This document is for any new agent (Claude or otherwise) or contributor taking over TaskFlow.

## 1. What this project is
TaskFlow is a task-management API (users, projects, tasks, comments) built as a learning project. The learner is building it to productionize their skills and to show SDET and backend work in job interviews.

## 2. Who you are working with
- Basic Python, MySQL, MongoDB, and CRUD. New to FastAPI, testing frameworks, Docker, CI/CD, and Azure.
- Works 3 hours a day in PyCharm on Windows (PowerShell).
- Prefers to type the code. Wants explanations and reviews, not finished code.

## 3. Current state
Last checkpoint: 2026-12-28 02:27
- Day 9 of 30 done (Week 2): PR #47 (DI) and PR #48 (hook `check=False`) merged; issue #18 closed. `main` is at `69dace8`. Day 10 is next (issue #19), the last day of Week 2.
- Code now: router -> `UserService` -> `InMemoryUserRepository`. `api/dependencies.py` holds the one app-wide repository and the providers `get_user_repository` and `get_user_service`; endpoints take `Annotated[UserService, Depends(get_user_service)]`. `tests/conftest.py` `client` fixture overrides `get_user_repository` with a fresh repository per test. 44 tests pass; `ruff check .` and `mypy src tests` clean.
- Wrap-up branch `docs/day-09-wrap-up`: PLAN.md (Day 9 ticked, Day log, PLW1510 backlog item ticked), tracker row 9 DONE, this file. Drafted by Claude; learner commits, pushes, opens the PR.
- Process rule: learner opens the PR, sends the link, Claude checks it, then the learner merges. Slipped on #46, #47 and #48 (on #47 it let a missing commit through). Run `git branch --show-current` before every commit.
- Pace: Days 8 and 9 delivered with heavy support; the learner asked Claude to write most of the Day 9 code. Day 10 is mostly test writing, a good day for the learner to type everything.
- Open (learner promised after the Day 9 wrap-up): break-it exercise results; 4 fixture questions (repository created inside the fixture; what the override changes; when the test runs relative to `yield`; why `clear()`); how DI makes the API easier to test. Older: mypy vs dict; `pydantic[email]` in `dependencies` vs `dev`; one parametrized test vs five; Day 6 (why routers do not import `main`); 5 Week 1 review questions.

## 4. Next action
1. Ask the open Day 9 questions (above) before new code.
2. Day 10 (issue #19): from updated `main`, `git switch -c test/day-10-users-api-tests`. Already done: shared `client` fixture, order independence, 201/409/422 for POST, 200/404 for GET by id, empty list. Gaps for the learner to write: `GET /users` returns created users; parametrized 422 cases for POST (missing name, missing email, name too short, name too long); `GET /users/abc` returns 422.
3. Issue why-question: why must tests never depend on run order?
4. PR with `Closes #19`; Claude checks before the learner merges. Then the Week 2 pace check (Friday demo: users CRUD in `/docs` with 201/404/409/422) and the update/delete decision in the backlog.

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
