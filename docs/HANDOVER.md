# Handover: start here

This document is for any new agent (Claude or otherwise) or contributor taking over TaskFlow.

## 1. What this project is
TaskFlow is a task-management API (users, projects, tasks, comments) built as a learning project. The learner is building it to productionize their skills and to show SDET and backend work in job interviews.

## 2. Who you are working with
- Basic Python, MySQL, MongoDB, and CRUD. New to FastAPI, testing frameworks, Docker, CI/CD, and Azure.
- Works 3 hours a day in PyCharm on Windows (PowerShell).
- Prefers to type the code. Wants explanations and reviews, not finished code.

## 3. Current state
Last checkpoint: 2026-12-17 19:17
- Day 6 of 30 next (Week 2: FastAPI and Pydantic). Week 1 (Days 1 to 5) done; Week 1 demo met.
- PR #8 (Day 5 domain tests, branch `test/day-05-domain-rules`) is OPEN; this wrap-up is on `docs/day-05-week-1-wrap-up`. The learner merges both (admin bypass + squash).
- On `main` after PR #8: `main.py` (`GET /health`), `domain.py` (`TaskStatus` StrEnum + 4 frozen dataclasses), `config.py` (`Settings`), `.env.example`; `tests/test_domain.py` (`make_task` builder, 13 behaviour tests + 4 creation tests), `tests/test_config.py`, `tests/test_health.py`. 30 tests pass; ruff clean except PLW1510 in the hook; mypy (pydantic plugin) clean.
- Week 1 pace check: Green on delivery, but why-answers still need support. Keep Week 2 at normal pace, no pull-forward (PLAN.md Decision log, Dec 17).
- Learner's call, still open: delete the 4 `test_create_*`/`test_project` data tests (test 5 already builds every entity; test 11 duplicates the `assignee_id is None` check).
- Learner habits to reinforce: `git add` before `git commit` and read its output (`git log --oneline -1`); imports at the top; cut branches from updated `main`; `python -m pip`.
- Known gap: `docs/tracker.csv` goals for Days 2 to 6 do not match PLAN.md. PLAN.md is the source of truth.

## 4. Next action
1. Learner merges PR #8, then the Week 1 wrap-up docs PR.
2. Week 1 review answers (asked Dec 17): `==` vs `is`; fixed date vs `now()`; why frozen; `.env` vs production env vars; why branch + PR. Note gaps in the Day 6 Day log line.
3. Day 6: branch from updated `main` (`feat/day-06-users-router`); `APIRouter` for users, included in the app, visible in `/docs`. Start with the concept check (what a router is; why not put every route in `main.py`).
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
