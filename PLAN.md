# TaskFlow: 30-Day Plan

**Learner goal:** build an end-to-end, production-style backend and test suite that proves SDET and backend skills in interviews.
**Time budget:** 3 focused hours per day, Monday to Friday (about 2 h build, 30 min tests, 30 min git and notes).
**Current day:** Day 1 (Mon, Dec 7, 2026)
**Current status:** repo created on GitHub; first commit exists locally (`4f6a39a`); not yet pushed; `/health` endpoint not yet written.

Legend: `[ ]` todo, `[x]` done, `[~]` in progress.

## Day log
| Day | Date | Done | Notes |
|---|---|---|---|
| 1 | Dec 7 | repo, gitignore, first commit (local) | push pending; scaffold and /health pending |

---

## Week 1: Foundations and Git
- [~] **Day 1:** scaffold `src/taskflow`, `/health` endpoint, first pytest passing, push to GitHub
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
