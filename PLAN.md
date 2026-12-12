# TaskFlow: 30-Day Plan

**Learner goal:** build an end-to-end, production-style backend and test suite that proves SDET and backend skills in interviews.
**Time budget:** 3 focused hours per day, Monday to Friday (about 2 h build, 30 min tests, 30 min git and notes).
**Current day:** Day 2 (Tue, Dec 8, 2026)
**Current status:** Day 1 done. `GET /health` and first test merged via PR #3; branch-and-PR workflow in place (PRs #1 to #3).

Legend: `[ ]` todo, `[x]` done, `[~]` in progress.

## North star (Day 30)
A stranger can open the GitHub repo, see a green CI badge, hit a public `/health` on Azure, run the whole stack with `docker compose up`, and the learner can explain every layer and test choice in a 2-minute walkthrough.

## Weekly milestones (demo every Friday)
| Week | Friday demo |
|---|---|
| 1 | Package installs with `pip install -e ".[dev]"`; domain model with 10+ passing unit tests; one PR merged |
| 2 | Users CRUD in `/docs` with 201/404/409/422, all covered by API tests |
| 3 | Same tests pass on MySQL; Alembic migration; tasks filtered by status |
| 4 | Comments and activity in MongoDB; integration tests against both real DBs |
| 5 | `docker compose up` runs everything; JSON logs with request IDs; pre-commit green |
| 6 | CI green on PRs; app live on Azure; merge deploys; walkthrough written |

## Pace rules (checked every Friday)
- **Green** (all days done, learner answers the "why" questions without help): pull the next day forward or take one Bonus SDET item. Week 1 is light for someone who knows Python, so it can compress to 3 or 4 days.
- **Yellow** (one day slipped): carry it into the next week; no new scope.
- **Red** (two or more days behind, or the "why" answers are shaky): slow down, cut scope (for example, Bicep for the Container App only, not the databases) and note the cut in the Day log.
- Holidays (Dec 24 to Jan 1) are not counted as plan days. Skipped days shift the plan; they do not pile up.

## Day log
| Day | Date | Done | Notes |
|---|---|---|---|
| 1 | Dec 7 | repo pushed; src layout + pyproject; `GET /health` + `test_health_returns_ok`; PRs #1 to #3 merged; `protect_main` hook + git-workflow skill; gh CLI | Green. Practised branch/PR flow early (Day 3 topic). Open why-questions: `def` vs `async def`; shared TestClient risk |

---

## Week 1: Foundations and Git
- [x] **Day 1:** scaffold `src/taskflow`, `/health` endpoint, first pytest passing, push to GitHub
- [ ] **Day 2:** domain dataclasses: `User`, `Project`, `Task`, `Comment` (type hints, `frozen=True`)
- [ ] **Day 3:** feature branch and pull request for the domain code; merge to main
- [ ] **Day 4:** `config.py` with pydantic-settings; `.env.example`
- [ ] **Day 5:** unit tests for domain rules (10+ tests); week review

## Week 2: FastAPI and Pydantic
- [ ] **Day 6:** `APIRouter` for users, included in the app; visible in `/docs`
- [ ] **Day 7:** Pydantic v2 schemas: Create and Read models; 422 on bad input
- [ ] **Day 8:** in-memory user CRUD with 201, 404, and 409 (duplicate email)
- [ ] **Day 9:** dependency injection for repository and service
- [ ] **Day 10:** API tests for users (happy path, 404, 409, 422)

## Week 3: SQL backend (MySQL 8)
- [ ] **Day 11:** create the `taskflow` database and an app user (not root); write DDL for users, projects, tasks with foreign keys
- [ ] **Day 12:** SQLAlchemy 2.0 models (`Mapped`, `mapped_column`); session factory
- [ ] **Day 13:** SQL repositories behind the same interface; same tests pass
- [ ] **Day 14:** Alembic setup and first migration
- [ ] **Day 15:** projects and tasks with a foreign key; filter tasks by status

## Week 4: NoSQL backend (MongoDB)
- [ ] **Day 16:** `taskflow` Mongo database; insert and query comments in mongosh
- [ ] **Day 17:** Mongo repository for comments and activity (PyMongo or Motor)
- [ ] **Day 18:** configuration for both databases through `.env`
- [ ] **Day 19:** `POST /tasks/{id}/comments` and activity list; async where needed
- [ ] **Day 20:** integration tests against real MySQL and Mongo

## Week 5: Production hygiene
- [ ] **Day 21:** secrets audit; `.env` never tracked
- [ ] **Day 22:** structured JSON logging; request ID middleware; consistent error responses
- [ ] **Day 23:** ruff, mypy, pre-commit hooks
- [ ] **Day 24:** multi-stage Dockerfile (non-root) and docker-compose (API, MySQL, Mongo)
- [ ] **Day 25:** README run instructions verified by a clean run; ADR on two databases

## Week 6: CI/CD, Azure, and SDET polish
- [ ] **Day 26:** GitHub Actions: ruff, mypy, pytest with coverage and JUnit report on every PR
- [ ] **Day 27:** Azure subscription, resource group, budget alert, `az login`
- [ ] **Day 28:** push image to Azure Container Registry; run in Azure Container Apps; `/health` public
- [ ] **Day 29:** Bicep for resource group, registry, Container App, MySQL, Cosmos DB (Mongo API); `what-if` passes
- [ ] **Day 30:** deploy on merge to main; teardown; interview walkthrough written

## Bonus SDET track (Weeks 7 and 8, after Day 30)
- [ ] Playwright UI tests for a task board, using page objects
- [ ] Contract tests from the OpenAPI schema (Schemathesis)
- [ ] Locust performance test (define a p95 target before running)
- [ ] Flaky-test policy: retries with reason logging, quarantine marker, flake report in CI
- [ ] Allure or JUnit reports published as CI artifacts
- [ ] Test strategy section finished in README

## Backlog (do not start without adding it to a day)
- [ ] Authentication (JWT) for write endpoints
- [ ] Pagination on list endpoints
- [ ] Rate limiting
- [ ] Azure Key Vault for secrets

## Decision log
| Date | Decision | Why |
|---|---|---|
| Dec 7 | Project named TaskFlow; repo `taskflow-api` | Matches the existing GitHub repo; rename to `taskflow-api-sdet` later is optional |
| Dec 7 | MySQL for users, projects, tasks; MongoDB for comments and activity | Shows both SQL and NoSQL design choices |
| Dec 7 | 30-day plan, 3 hours per day, Monday to Friday | Steady pace, time for real understanding |
| Dec 7 | Learner writes code; agents explain and review | Interview-ready understanding |
| Dec 7 | Daily reminder: weekdays 9:00 AM ET, push notification | Scheduled task created |
