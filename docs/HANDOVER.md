# Handover: start here

This document is for any new agent (Claude or otherwise) or contributor taking over TaskFlow.

## 1. What this project is
TaskFlow is a task-management API (users, projects, tasks, comments) built as a learning project. The learner is building it to productionize their skills and to show SDET and backend work in job interviews.

## 2. Who you are working with
- Basic Python, MySQL, MongoDB, and CRUD. New to FastAPI, testing frameworks, Docker, CI/CD, and Azure.
- Works 3 hours a day in PyCharm on Windows (PowerShell).
- Prefers to type the code. Wants explanations and reviews, not finished code.

## 3. Current state
Last checkpoint: 2026-12-27 22:01
- Day 8 of 30 done (Week 2): PR #45 squash-merged (`a57ada7`), issue #17 closed. Day 9 is next (issue #18).
- Code now: `api/users.py` router with a module-level `_service = UserService(InMemoryUserRepository())`: `POST /users` 201 / 409 / 422, `GET /users/{user_id}` 200 / 404, `GET /users`. `services/users.py` raises `EmailAlreadyExists` and `UserNotFound`; `repositories/memory/users.py` assigns `id` and UTC `created_at`. Responses use `UserRead.model_validate(user, from_attributes=True)`. 44 tests pass; ruff and mypy clean on `src` and `tests` (`ruff check .` flags the hook file: backlog).
- Known limits (Day 9 fixes the first): all API tests share one in-memory service, so each test uses its own email and `test_list_users_returns_empty_list` passes only because it runs first; duplicate check is not race-safe (MySQL UNIQUE, Day 11).
- Wrap-up branch `docs/day-08-wrap-up`: PLAN.md (Day 8 ticked, Day log, backlog: update/delete decision), tracker row 8 DONE, this file. Drafted by Claude; learner reviews, commits, opens the PR.
- Process rule: learner opens the PR, sends the link, Claude checks it (including `Closes #N`), then the learner merges. Run `git branch --show-current` before every commit.
- Pace: delivered with heavy support (Claude wrote the router fixes and the API tests on request). Keep Day 9 at normal scope; the learner types the Day 9 code, with smaller steps and hints.
- Open why-questions: mypy vs dict in own words; `pydantic[email]` in `dependencies` vs `dev`; one parametrized test vs five; Day 6 (why routers do not import `main`); 5 Week 1 review questions.

## 4. Next action
1. First thing (learner's plan): the break-it exercise. Change `HTTP_201_CREATED` to `HTTP_200_OK` in `api/users.py`, run `pytest tests/test_users.py -v`, note which test fails; restore. Then comment out the `EmailAlreadyExists` check in the service; which test fails? Restore; 44 passed.
2. Day 9 (issue #18): `git switch main`, `git pull --ff-only origin main`, `git switch -c feat/day-09-dependency-injection`.
3. Concept first: what `Depends` does, and why a fresh repository per test removes the order dependency. Then: a provider function for the service, endpoints take it via `Depends`, and a `client` fixture in `tests/conftest.py` that uses `app.dependency_overrides` to give each test a new `InMemoryUserRepository`.
4. Check: move `test_list_users_returns_empty_list` to the end of the file; it must still pass.
5. PR with `Closes #18`; Claude checks before the learner merges.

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
