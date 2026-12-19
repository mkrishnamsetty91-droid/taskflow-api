# Handover: start here

This document is for any new agent (Claude or otherwise) or contributor taking over TaskFlow.

## 1. What this project is
TaskFlow is a task-management API (users, projects, tasks, comments) built as a learning project. The learner is building it to productionize their skills and to show SDET and backend work in job interviews.

## 2. Who you are working with
- Basic Python, MySQL, MongoDB, and CRUD. New to FastAPI, testing frameworks, Docker, CI/CD, and Azure.
- Works 3 hours a day in PyCharm on Windows (PowerShell).
- Prefers to type the code. Wants explanations and reviews, not finished code.

## 3. Current state
Last updated: 2026-12-18 19:15 (end of Day 6)
- Day 7 of 30 next (Week 2: FastAPI and Pydantic). Day 7 = issue #16. Days 1 to 6 done.
- PR #41 merged (main at `a2ec416`): `src/taskflow/api/users.py` with `APIRouter(prefix="/users", tags=["users"])` and `GET /users` (path `""`) returning `[]` typed `list[dict[str, str]]`; `main.py` imports it as `users_router` and calls `app.include_router`. Issue #15 closed, card in Done.
- Also on `main`: `main.py` (`GET /health`), `domain.py` (`TaskStatus` StrEnum + 4 frozen dataclasses), `config.py` (`Settings`), `.env.example`; tests: `test_domain.py`, `test_config.py`, `test_health.py`, `test_users.py`. 31 tests pass; ruff clean except PLW1510 in the hook; mypy (pydantic plugin) clean.
- Board: issues #10 to #39 (Day N = issue #(N + 9)), private GitHub Project https://github.com/users/mkrishnamsetty91-droid/projects/2 (learner keeps it private). Issue and PR numbers share one counter, so PRs now start at #42.
- Day 6 lessons: routers never import `main` (first try did, silent 404); mypy checks consistency, not correctness; `response.json()` needs the call; a failing test can itself be wrong. Copy-pasting example snippets caused most of today's bugs.
- Unanswered why-questions: which bugs `test_list_users_returns_empty_list` catches; why `users.py` should not know `app`; what `__init__.py` does; plus the 5 Week 1 review questions (`==` vs `is`; fixed date vs `now()`; why frozen; `.env` vs production env vars; why branch + PR).
- Learner habits to reinforce: `git add` before `git commit` and read its output; save files (Ctrl+S) before checking; imports at the top; cut branches from updated `main`.
- Known gap: `docs/tracker.csv` goals for Days 2 to 7 do not match PLAN.md. PLAN.md is the source of truth.

## 4. Next action
1. Merge the Day 6 docs PR if still open; then `git switch main`, `git pull --ff-only origin main`, `git branch -D docs/day-06-wrap-up`.
2. Start with the Day 6 why-questions above (answers go in the Day 7 log line).
3. Day 7 (issue #16, drag to In Progress): branch `feat/day-07-user-schemas`; Pydantic v2 `UserCreate` and `UserRead` in `src/taskflow/schemas/`; 422 on bad input; `GET /users` returns `list[UserRead]`. Concept check first. The PR says `Closes #16`.
4. Optional chores from the backlog: PLW1510 in the hook; `httpx2` vs `httpx`.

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
