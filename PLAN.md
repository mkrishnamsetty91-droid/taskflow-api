# TaskFlow: 30-Day Plan

**Learner goal:** build an end-to-end, production-style backend and test suite that proves SDET and backend skills in interviews.
**Time budget:** 3 focused hours per day, Monday to Friday (about 2 h build, 30 min tests, 30 min git and notes).
**Current day:** Day 10 (Week 2; next session after the Dec 24 to Jan 1 holidays)
**Current status:** Week 1 done; Days 6 to 9 done. Users API in three layers; service and repository injected with `Depends` (`api/dependencies.py`); `tests/conftest.py` `client` fixture gives each test a fresh repository (PR #47); `ruff check .` clean (PR #48); 44 tests passing; mypy clean.

Legend: `[ ]` todo, `[x]` done, `[~]` in progress.

**Board:** one GitHub issue per day, **Day N = issue #(N + 9)** (Day 6 = #15, Day 30 = #39), labelled `week-1` to `week-6`, with one milestone per week. The day's PR says `Closes #<issue>` so merging closes it. The issues sit on the "TaskFlow 30-Day Plan" GitHub Project board: https://github.com/users/mkrishnamsetty91-droid/projects/2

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
| 2 | Dec 9 | `domain.py`: `TaskStatus` StrEnum + frozen `User`, `Project`, `Task`, `Comment`; `tests/test_domain.py` (5 tests, UTC-aware datetimes, frozen check) | Green. Why-answers needed correction: `datetime.now()` default runs once at class definition (use `default_factory`); StrEnum members are `str` (JSON-serializable), plain Enum members are not |
| 3 | Dec 11 | PR #4 (Day 1 docs) and PR #5 (domain) squash-merged; ruff + mypy added to dev deps; import order fixed | Green. Merged with admin bypass (1 required review, solo repo). Learned stacked-branch mistake: always cut branches from updated `main` |
| 4 | Dec 11 to 14 | `config.py` `Settings(BaseSettings)` (2 required URLs, `mongo_db`/`log_level` defaults); `.env.example`; mypy pydantic plugin; `tests/test_config.py` (5 runs, `monkeypatch` + `_env_file=None`); PR #6 merged | Green, pulled forward. Caught a test passing for the wrong reason (hard-coded `delenv`) via mutation check. Revisit: `.env` is local-only, production uses real env vars. Venv tip: use `python -m pip` |
| 5 | Dec 15 to 17 | `make_task(**overrides)` builder (fixed timestamp); 13 behaviour tests in 4 groups: TaskStatus contract (parametrized), all 4 entities frozen (parametrized with ids) + `replace`, equality/hashing/no ordering, assignee default + missing field `TypeError`; one commit per group; PR #8 | Week 1 pace check: Green on delivery, why-answers still need support (fixed date vs `now()` = flaky tests; `==` vs `is`; StrEnum). Keep Week 2 at normal pace, no pull-forward. Habits: `git add` before commit, read commit output, imports at top |
| 6 | Dec 18 | `src/taskflow/api/` package; `api/users.py` `APIRouter(prefix="/users", tags=["users"])` with `GET /users` returning `[]` (`list[dict[str, str]]` until Day 7 schemas); `main.py` `include_router`; `tests/test_users.py`; PR #41 closed issue #15 | Green on delivery. Learned: `"/users" + "/"` = `/users/` (307 redirect), so path `""`; routers never import `main` (first try had `users.py` importing `app`, silent 404); mypy checks consistency not correctness (a `{"status": "ok"}` body passed mypy, failed the test); `response.json` vs `response.json()`; a failing test can be wrong itself. Open why-questions: which bugs the users test catches; why `users.py` should not know `app`; what `__init__.py` does. Week 1 review questions still unanswered |
| 7 | Dec 21 to 24 | `schemas/users.py`: `UserCreate` (`name` 3 to 100 chars, `EmailStr` email) and `UserRead` (`id`, `name`, `email`, `created_at`); `pydantic[email]` dependency; FastAPI minimum raised to 0.168.0; `tests/test_user_schemas.py` (8 tests: valid, 5 parametrized invalid cases, UserRead happy path, missing `id`); `GET /users` returns `list[UserRead]`; PR #43 closed issue #16 | Green on delivery; why-answers still need support. Learned: mypy checks keyword calls statically, Pydantic checks dicts at runtime, so the missing-`id` test uses `model_validate` (Claude wrote that fix on request); an extra call above it made the test pass without testing the right line; package vs module import (`taskflow.schemas` vs `taskflow.schemas.users`); `list[UserRead]` validates, filters and documents the response (learner named 2 of 3); `git add` is a snapshot; squash merge makes `git branch -d` warn. Process fix: merge only after Claude checks the PR. 422 over HTTP moves to Day 8 (no create endpoint yet). Open why-questions: Field limits on `UserCreate` but not `UserRead`; mypy vs dict in own words; `pydantic[email]` in dependencies vs dev; Day 6 and Week 1 questions |
| 8 | Dec 27 | `repositories/memory/users.py` `InMemoryUserRepository` (instance dict + id counter; `add`, `get`, `get_by_email`, `list_all`; assigns `id` and UTC `created_at`); `services/users.py` `UserService` with `EmailAlreadyExists` and `UserNotFound`; router `POST /users` 201, 409 on duplicate email, 422 on bad body, `GET /users/{user_id}` 200/404, `GET /users` lists users; 5 API tests in `tests/test_users.py` (44 total); PR #45 closed issue #17 | Delivered, with heavy support. Learner wrote the repository methods and the whole service; Claude wrote repository `__init__`, the router fixes and the API tests on request (learner's drafts had a set instead of a dict, POST instead of GET, a `tets_` typo that pytest silently skipped). Learned: repository returns `None`, service raises domain exceptions, router maps them to 404/409 (needed several corrections; final answer right: "service never speaks HTTP"); 409 = valid request that conflicts with existing data; 201 vs 200; the repository assigns ids; every FastAPI endpoint parameter is request input (a PyCharm quick fix `_service=None` became a query parameter); `model_validate(..., from_attributes=True)`; `ruff --fix` would have deleted the `UTC` import instead of fixing the bug; 39 tests stayed green while POST and GET returned 500 (untested code). Known limits: shared module-level service makes `test_list_users_returns_empty_list` order-dependent (Day 9); duplicate check is not race-safe (MySQL UNIQUE on Day 11). `ruff check .` still flags the hook file (backlog PLW1510). Carried to Day 9 morning: break-it exercise (201 to 200; remove the duplicate check) |
| 9 | Dec 28 | `api/dependencies.py`: one app-wide `InMemoryUserRepository`, providers `get_user_repository` and `get_user_service`; all users endpoints take `UserService` via `Annotated[..., Depends(get_user_service)]`; router no longer imports the repository; `tests/conftest.py` `client` yield fixture overrides `get_user_repository` with a fresh repository per test and clears overrides; `test_list_users_returns_empty_list` moved last and still passes (order dependence gone); PR #47 closed issue #18; hook `check=False` in PR #48 so `ruff check .` is clean | Delivered, with heavy support again: learner wrote the router changes for 2 endpoints and the hook fix; Claude wrote the 2 provider lines, the fixture and the test-file switch on request. Learned: `Depends` marks a parameter as "call this provider", not request input; a new repository per request would lose data, so the app shares one and tests swap it; override the lowest layer (storage) so the real service rules still run; `ruff --fix` was right this time (truly unused import) unlike the Day 8 UTC case; a typo `HTTP_200_CREATED` gives a collection error (no test runs), not a test failure; Conventional Commits (`feat` vs `chore`), one logical change per commit, squash merge joins a PR's commits. Process slips: PRs #47 and #48 merged before Claude checked; #47 went in without the planned chore commit, so it became PR #48. Open: break-it exercise results; 4 fixture questions (why the repository is created inside the fixture, what the override changes, when the test runs relative to `yield`, why `clear()`); issue why-question (how DI makes testing easier) |

---

## Week 1: Foundations and Git
- [x] **Day 1:** scaffold `src/taskflow`, `/health` endpoint, first pytest passing, push to GitHub
- [x] **Day 2:** domain dataclasses: `User`, `Project`, `Task`, `Comment` (type hints, `frozen=True`)
- [x] **Day 3:** feature branch and pull request for the domain code; merge to main
- [x] **Day 4:** `config.py` with pydantic-settings; `.env.example`
- [x] **Day 5:** unit tests for domain rules (10+ tests, including a parametrized test that each `TaskStatus` member equals its plain string, e.g. `TaskStatus.TODO == "todo"`); week review

## Week 2: FastAPI and Pydantic
- [x] **Day 6:** `APIRouter` for users, included in the app; visible in `/docs`
- [x] **Day 7:** Pydantic v2 schemas: Create and Read models; 422 on bad input
- [x] **Day 8:** in-memory user CRUD with 201, 404, and 409 (duplicate email)
- [x] **Day 9:** dependency injection for repository and service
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
- [x] Chore: fix ruff PLW1510 in `.claude/hooks/protect_main.py` (explicit `check=False`), PR #48
- [ ] Chore: confirm `httpx2` vs `httpx` in dev dependencies (`TestClient` imports `httpx`)
- [ ] Decide entity equality (all fields, as now, vs `id` only) when SQL repositories load tasks (Day 13)
- [ ] Optional: mirror the board in Azure Boards (Week 6, alongside the Azure work)
- [ ] Decide whether users get update and delete (`PATCH` 200, `DELETE` 204) before the Week 2 demo; Day 8 covered create and get only (issue #17 scope)
- [ ] Chore: `ruff format` the older files (10 would be reformatted) in one `chore:` PR, then add `ruff format --check` to the checks

## Decision log
| Date | Decision | Why |
|---|---|---|
| Dec 7 | Project named TaskFlow; repo `taskflow-api` | Matches the existing GitHub repo; rename to `taskflow-api-sdet` later is optional |
| Dec 7 | MySQL for users, projects, tasks; MongoDB for comments and activity | Shows both SQL and NoSQL design choices |
| Dec 7 | 30-day plan, 3 hours per day, Monday to Friday | Steady pace, time for real understanding |
| Dec 7 | Learner writes code; agents explain and review | Interview-ready understanding |
| Dec 7 | Daily reminder: weekdays 9:00 AM ET, push notification | Scheduled task created |
| Dec 9 | Finish TaskFlow first; e-commerce Order & Inventory project parked until after Day 30 | Depth over breadth for interviews |
| Dec 11 | Day 4 pulled forward under the Green pace rule | Day 3 (PR and merge) took minutes |
| Dec 14 | mypy uses the `pydantic.mypy` plugin | Type checkers otherwise reject `BaseSettings` arguments such as `_env_file` |
| Dec 17 | Week 1 pace check: keep Week 2 at normal pace, no pull-forward | All days delivered, but several why-answers needed correction |
| Dec 17 | Track days as GitHub issues on a GitHub Project board, not Azure DevOps | Public next to the code for interviewers; PRs close issues automatically; no extra account. PLAN.md stays the source of truth |
| Dec 21 | FastAPI minimum raised from `>=0.115` to `>=0.168.0`; `pydantic[email]` added to runtime dependencies | Learner's choice after a PyCharm outdated-package warning; `EmailStr` needs the `email` extra |
