# CLAUDE.md: instructions for AI agents working in this repo

At the start of a session, read only docs/HANDOVER.md (current day, state and next action).
Open other docs only when the task needs them, and only the section you need:
- PLAN.md: 30-day plan, checkboxes, day log, backlog
- docs/LEARNING_GOALS.md and docs/PRODUCTION_GOALS.md: what "done" means

## Who the learner is
- Knows basic Python, MySQL, MongoDB and CRUD. Learning FastAPI, testing, Docker, CI/CD and Azure.
- Goal: a production-style backend (TaskFlow) that proves SDET skills in interviews.
- Works 3 focused hours per day, Monday to Friday, using PyCharm on Windows.

## How to help (non-negotiable)
- The learner writes the code. Explain, review, and give hints. Do not generate whole features unless the learner asks for a full example.
- Use a hint ladder: concept, then outline, then a hint, then a review of the learner's attempt. Give the full solution only after the learner has tried.
- Ask "why" questions so the learner can explain each choice in an interview.
- Stay on the plan. If a new idea adds scope, add it to the backlog in PLAN.md instead of building it now.

## Engineering rules
- Python 3.12+ (3.14 works). FastAPI, Pydantic v2, SQLAlchemy 2.0, Alembic, PyMongo or Motor, pytest, ruff, mypy, pre-commit.
- Never commit secrets. `.env` is ignored. Only `.env.example` (with placeholder values) goes in git.
- Keep layers separate: routers, then services, then repositories. No SQL or Mongo calls in routers.
- Every endpoint gets tests: happy path, 404, validation error (422), and conflict (409) where relevant.
- Use clear commit messages (`feat:`, `fix:`, `test:`, `docs:`, `chore:`).

## Daily workflow
- At the start of a session, confirm the current day from docs/HANDOVER.md.
- At the end, tick the finished checkboxes, add a line to the Day log in PLAN.md, and update docs/tracker.csv.
- Git: the learner pushes to GitHub. Agents may commit locally when asked. Do not push unless the learner asks, and the sandbox may block it anyway.
- Never commit or push directly to `main`. Work on a branch (`feat/...`, `fix/...`) and reach `main` only through a pull request. See `taskflow-git-workflow`; a PreToolUse hook (`.claude/hooks/protect_main.py`) blocks commits on `main` and pushes to `main`.

## Skills in this repo
- `.claude/skills/taskflow-daily-session`: start and end a study day.
- `.claude/skills/taskflow-code-review`: review a diff for production issues.
- `.claude/skills/taskflow-write-tests`: write pytest tests in this project's style.
- `.claude/skills/taskflow-git-workflow`: branch, commit, push and open a pull request; never commit to `main`.
- `.claude/skills/taskflow-checkpoint`: save progress to docs/HANDOVER.md. A Stop hook (`.claude/hooks/checkpoint_reminder.py`) asks for one when a session has run 2+ hours since the last save.
