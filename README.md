# TaskFlow API

A task-management backend built in Python to learn production-style API development and SDET-level test automation.

**Status:** Day 1 of 30 (see [PLAN.md](PLAN.md)).

## What it does
TaskFlow manages users, projects, tasks, and comments.
- **MySQL** stores users, projects, and tasks (relational data with foreign keys).
- **MongoDB** stores comments and the activity log (document data).

## Stack
Python 3.12+, FastAPI, Pydantic v2, SQLAlchemy 2.0, Alembic, MySQL 8, MongoDB, PyMongo or Motor, pytest, ruff, mypy, pre-commit, Docker, GitHub Actions, Azure (Container Apps, Container Registry, MySQL Flexible Server, Cosmos DB for MongoDB), Bicep.

## Quick start (Day 1 onward)
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -e ".[dev]"
uvicorn taskflow.main:app --reload --app-dir src
```
Open http://127.0.0.1:8000/docs.

## Run tests
```powershell
pytest -v
```

## Documentation
| File | Purpose |
|---|---|
| [PLAN.md](PLAN.md) | 30-day plan, checklists, and day log |
| [docs/HANDOVER.md](docs/HANDOVER.md) | Start here if you are a new agent or contributor |
| [docs/LEARNING_GOALS.md](docs/LEARNING_GOALS.md) | Skills to learn, with checkboxes |
| [docs/PRODUCTION_GOALS.md](docs/PRODUCTION_GOALS.md) | What "production-ready" means for this project |
| [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) | Layers, data model, endpoints |
| [docs/TEST_STRATEGY.md](docs/TEST_STRATEGY.md) | Test pyramid and what each layer covers |
| [docs/tracker.csv](docs/tracker.csv) | Daily tracker (open in Excel or Google Sheets) |
| [CLAUDE.md](CLAUDE.md) | Instructions for AI agents working in this repo |
