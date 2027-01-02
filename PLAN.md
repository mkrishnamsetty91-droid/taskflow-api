# TaskFlow: 30-Day Plan

**Learner goal:** build an end-to-end, production-style backend and test suite that proves SDET and backend skills in interviews.
**Time budget:** 3 focused hours per day, Monday to Friday (about 2 h build, 30 min tests, 30 min git and notes).
**Current day:** Day 20 (Week 4; next session after the Dec 24 to Jan 1 holidays)
**Current status:** Weeks 1 to 3 done; Days 16 to 19 done. API for users, projects and tasks (MySQL, schema by Alembic) and for a task's comments and activity (MongoDB, PyMongo). Both databases configured through `Settings`; `GET /health/ready` checks both. 127 tests passing on in-memory and real databases; `ruff check .` and mypy clean.

Legend: `[ ]` todo, `[x]` done, `[~]` in progress.

**Board:** one GitHub issue per day, **Day N = issue #(N + 9)** (Day 6 = #15, Day 30 = #39), labelled `week-1` to `week-6`, with one milestone per week. The day's PR says `Closes #<issue>` so merging closes it. The issues sit on the "TaskFlow 30-Day Plan" GitHub Project board: https://github.com/users/mkrishnamsetty91-droid/projects/2

## North star (Day 30)
A stranger can open the GitHub repo, see a green CI badge, hit a public `/health` on Azure, run the whole stack with `docker compose up`, and the learner can explain every layer and test choice in a 2-minute walkthrough.

## Weekly milestones (demo every Friday)
| Week | Friday demo |
|---|---|
| 1 | Package installs with `pip install -e ".[dev]"`; domain model with 10+ passing unit tests; one PR merged | | Green. Practised the branch and PR flow early (Day 3 topic) |
| 2 | Users CRUD in `/docs` with 201/404/409/422, all covered by API tests | | Green. Learned: a `datetime.now()` default runs once at class definition (use `default_factory`); StrEnum members are `str` (JSON-serializable), plain Enum members are not |
| 3 | Same tests pass on MySQL; Alembic migration; tasks filtered by status |
| 4 | Comments and activity in MongoDB; integration tests against both real DBs |
| 5 | `docker compose up` runs everything; JSON logs with request IDs; pre-commit green | | Week 1 pace check: Green on delivery; Week 2 at normal pace, no pull-forward. Learned: a fixed date instead of `now()` keeps tests deterministic; `==` vs `is`; StrEnum. Habits: `git add` before commit, read the commit output, imports at the top |
| 6 | CI green on PRs; app live on Azure; merge deploys; walkthrough written | | Green. Learned: `"/users" + "/"` = `/users/` (307 redirect), so the path is `""`; routers never import `main`; mypy checks consistency, not correctness; `response.json` vs `response.json()`; a failing test can itself be wrong |

## Pace rules (checked every Friday)
- **Green** (all days done, learner answers the "why" questions without help): pull the next day forward or take one Bonus SDET item. Week 1 is light for someone who knows Python, so it can compress to 3 or 4 days.
- **Yellow** (one day slipped): carry it into the next week; no new scope.
- **Red** (two or more days behind, or the "why" answers are shaky): slow down, cut scope (for example, Bicep for the Container App only, not the databases) and note the cut in the Day log.
- Holidays (Dec 24 to Jan 1) are not counted as plan days. Skipped days shift the plan; they do not pile up.

## Day log
| Day | Date | Done | Notes |
|---|---|---|---|
| 1 | Dec 7 | repo pushed; src layout + pyproject; `GET /health` + `test_health_returns_ok`; PRs #1 to #3 merged; `protect_main` hook + git-workflow skill; gh CLI | Green. Practised the branch and PR flow early (Day 3 topic) |
| 2 | Dec 9 | `domain.py`: `TaskStatus` StrEnum + frozen `User`, `Project`, `Task`, `Comment`; `tests/test_domain.py` (5 tests, UTC-aware datetimes, frozen check) | Green. Learned: a `datetime.now()` default runs once at class definition (use `default_factory`); StrEnum members are `str` (JSON-serializable), plain Enum members are not |
| 3 | Dec 11 | PR #4 (Day 1 docs) and PR #5 (domain) squash-merged; ruff + mypy added to dev deps; import order fixed | Green. Merged with admin bypass (1 required review, solo repo). Learned stacked-branch mistake: always cut branches from updated `main` |
| 4 | Dec 11 to 14 | `config.py` `Settings(BaseSettings)` (2 required URLs, `mongo_db`/`log_level` defaults); `.env.example`; mypy pydantic plugin; `tests/test_config.py` (5 runs, `monkeypatch` + `_env_file=None`); PR #6 merged | Green, pulled forward. Caught a test passing for the wrong reason (hard-coded `delenv`) via mutation check. Revisit: `.env` is local-only, production uses real env vars. Venv tip: use `python -m pip` |
| 5 | Dec 15 to 17 | `make_task(**overrides)` builder (fixed timestamp); 13 behaviour tests in 4 groups: TaskStatus contract (parametrized), all 4 entities frozen (parametrized with ids) + `replace`, equality/hashing/no ordering, assignee default + missing field `TypeError`; one commit per group; PR #8 | Week 1 pace check: Green on delivery; Week 2 at normal pace, no pull-forward. Learned: a fixed date instead of `now()` keeps tests deterministic; `==` vs `is`; StrEnum. Habits: `git add` before commit, read the commit output, imports at the top |
| 6 | Dec 18 | `src/taskflow/api/` package; `api/users.py` `APIRouter(prefix="/users", tags=["users"])` with `GET /users` returning `[]` (`list[dict[str, str]]` until Day 7 schemas); `main.py` `include_router`; `tests/test_users.py`; PR #41 closed issue #15 | Green. Learned: `"/users" + "/"` = `/users/` (307 redirect), so the path is `""`; routers never import `main`; mypy checks consistency, not correctness; `response.json` vs `response.json()`; a failing test can itself be wrong |
| 7 | Dec 21 to 24 | `schemas/users.py`: `UserCreate` (`name` 3 to 100 chars, `EmailStr` email) and `UserRead` (`id`, `name`, `email`, `created_at`); `pydantic[email]` dependency; FastAPI minimum raised to 0.168.0; `tests/test_user_schemas.py` (8 tests: valid, 5 parametrized invalid cases, UserRead happy path, missing `id`); `GET /users` returns `list[UserRead]`; PR #43 closed issue #16 | Green. Learned: mypy checks keyword calls statically, Pydantic checks dicts at runtime, so the missing-`id` test uses `model_validate`; a passing test can still test the wrong line; package vs module imports (`taskflow.schemas` vs `taskflow.schemas.users`); `list[UserRead]` validates, filters and documents the response; `git add` is a snapshot; squash merge makes `git branch -d` warn. 422 over HTTP moved to Day 8 (no create endpoint yet) |
| 8 | Dec 27 | `repositories/memory/users.py` `InMemoryUserRepository` (instance dict + id counter; `add`, `get`, `get_by_email`, `list_all`; assigns `id` and UTC `created_at`); `services/users.py` `UserService` with `EmailAlreadyExists` and `UserNotFound`; router `POST /users` 201, 409 on duplicate email, 422 on bad body, `GET /users/{user_id}` 200/404, `GET /users` lists users; 5 API tests in `tests/test_users.py` (44 total); PR #45 closed issue #17 | Green. Learned: the repository returns `None`, the service raises domain exceptions, the router maps them to 404/409 ("the service never speaks HTTP"); 409 = a valid request that conflicts with existing data; 201 vs 200; the repository assigns ids; every FastAPI endpoint parameter is request input; `model_validate(..., from_attributes=True)`; `ruff --fix` can delete a needed import instead of fixing the bug; green tests prove only what they test. Known limits: shared module-level service made the empty-list test order-dependent (fixed Day 9); the duplicate check is not race-safe (MySQL UNIQUE, Day 11) |
| 9 | Dec 28 | `api/dependencies.py`: one app-wide `InMemoryUserRepository`, providers `get_user_repository` and `get_user_service`; all users endpoints take `UserService` via `Annotated[..., Depends(get_user_service)]`; router no longer imports the repository; `tests/conftest.py` `client` yield fixture overrides `get_user_repository` with a fresh repository per test and clears overrides; `test_list_users_returns_empty_list` moved last and still passes (order dependence gone); PR #47 closed issue #18; hook `check=False` in PR #48 so `ruff check .` is clean | Green. Learned: `Depends` marks a parameter as "call this provider", not request input; a new repository per request would lose data, so the app shares one and tests swap it; override the lowest layer (storage) so the real service rules still run; a collection error (no test runs) vs a test failure; Conventional Commits (`feat` vs `chore`), one logical change per commit, squash merge joins a PR's commits |
| 10 | Dec 28 | `tests/test_users.py` from 6 to 12 runs: `test_list_users_returns_created_users` (2 POSTs, GET, emails in order); `test_create_user_returns_422_for_invalid_body` parametrized (missing name, missing email, name too short, name too long); `test_get_user_returns_422_for_non_integer_id` asserting `detail[0]["loc"] == ["path", "user_id"]`; 50 tests total; PR #50 closed issue #19 | Green. Learned: arrange may use POST while act uses GET; a repeated dict key silently keeps only the last value; ERROR (setup or collection failed) vs FAILED (an assert was false); fixtures are found by parameter name; a decorator wraps the function directly below it; assert exact text only for messages you wrote (404 `detail`) and structure (`loc`) for library-generated 422s; never guess expected values; `git push -u origin <branch>` |
| 11 | Dec 29 | MySQL 8.0.45: `taskflow` database (`utf8mb4`, `utf8mb4_0900_ai_ci`); app user `taskflow_app`@`localhost` with 9 privileges on `taskflow.*` only; `db/setup.sql` (idempotent, placeholder password) and `db/schema.sql` (`users`, `projects`, `tasks`; named FKs: `owner_id` RESTRICT, `project_id` CASCADE, `assignee_id` SET NULL); tables created as `taskflow_app`; PR #52 closed issue #20 | Green. Learned: least privilege limits the blast radius of a bug, leaked credential or SQL injection; `ON taskflow.*` vs `ON *.*`; `GRANT USAGE` means no privileges; `RENAME USER` keeps grants and password; `utf8mb4` stores every language and emoji, `_ci` collation makes `UNIQUE` email case-insensitive; `ON DELETE` RESTRICT vs CASCADE vs SET NULL (SET NULL needs a nullable column); keep `VARCHAR` lengths in step with Pydantic limits (otherwise a 500 instead of a 422); verified behaviour, not just creation: denied `CREATE DATABASE` and `mysql.user` reads, and each delete rule, the unique email and the enum in a rolled-back transaction; idempotent scripts (`IF NOT EXISTS`); infrastructure as code (setup captured in the repo, not only in Workbench); `mysql_config_editor` login path keeps the password out of chat and repo |
| 12 | Dec 30 | `sqlalchemy>=2.0` and `pymysql[rsa]>=1.1` as runtime dependencies; `src/taskflow/db/models.py` (`Base`, `UserModel`, `ProjectModel`, `TaskModel` with `Mapped`/`mapped_column`, named FKs RESTRICT/CASCADE/SET NULL); `src/taskflow/db/session.py` (`engine` from `Settings.mysql_url` with `pool_pre_ping=True`, `SessionLocal` factory); `tests/integration/test_db_session.py` (`SELECT 1`; connects as `taskflow_app`, not root); PR #54 closed issue #21 | Green. Learned: engine = one database address plus a connection pool, created once; session = one unit of work that borrows a connection, created per request; `Mapped[int]` means NOT NULL, `Mapped[int | None]` allows NULL (SET NULL needs it, and the type must tell the truth for mypy); column pattern `name: Mapped[type] = mapped_column(...)`; `Enum(..., values_callable=...)` stores enum values (`todo`) instead of names (`TODO`); `server_default` vs `default`; checked the models by compiling their CREATE TABLE against `db/schema.sql`; the app is its own database client, so it needs its own credentials (kept in git-ignored `.env`, later GitHub Secrets and Key Vault); `<placeholder>` brackets are part of the placeholder; special characters in a URL password must be URL-encoded; `Access denied ... using password: YES` means a wrong credential, not a driver or network problem; `pymysql[rsa]` for MySQL 8 `caching_sha2_password`; a test without `assert` always passes, so break it to prove it can fail; integration tests live apart from the in-memory tests |
| 13 | Dec 30 | `repositories/base.py` `UserRepository` Protocol; `UserService` depends on it; `repositories/sql/users.py` `SqlUserRepository(session)` (`session.get`, `select().where()`, `scalars`, `_to_domain` converts `UserModel` to `User`, `created_at` set in UTC in Python); `api/dependencies.py` `get_session` yields one Session per request, the running app uses MySQL; in-memory `get_by_email` case-insensitive like MySQL; `client` fixture parametrized over `memory` and `mysql`, `mysql_session` rolls back each test; new 409 test for a duplicate email in another case; 66 tests; PR #56 closed issue #22 | Green. Learned: `Protocol` = an interface checked by shape (structural typing), no inheritance needed; dependency inversion (the service names what it needs, storages fit it); the ORM model stops in the repository, services only see domain objects; `scalar` (one or None) vs `scalars` (many); `select().where()` sends values as parameters (no SQL injection); `commit()` lets AUTO_INCREMENT fill the id, so no counter; AUTO_INCREMENT never goes back after a rollback (never assume ids or no gaps); MySQL `NOW()` is the server's local time, not UTC; a `yield` dependency closes the session after the response (with `return` the pool would run dry); transaction + savepoint per test keeps MySQL clean; a fixture with `params` runs every test on both storages; a break-it run shows which storage enforces a rule |
| 14 | Jan 1 | `alembic` runtime dependency; `alembic init`; `alembic/env.py` reads the URL from `Settings` and uses `Base.metadata`; `alembic.ini` holds no credentials; constraint naming convention on `Base`; first migration `1d01bd28736b` creates users, projects, tasks; `alembic upgrade head` on an empty database; `db/schema.sql` kept as a marked reference file; PR #58 closed issue #23 | Learned: `schema.sql` can only create tables once and cannot change existing ones; Alembic saves each schema change as a migration file, and the database records which ones it has run (`alembic_version`); `alembic upgrade head` applies only what is missing, so running it again is safe; `downgrade` undoes a migration; autogenerate compares the models with the database, and the generated file is reviewed before it runs |
| 15 | Jan 1 | Two sessions. Part 1 (PR #60): `POST /projects` (201; 404 unknown owner; 422), `GET /projects/{id}` (200; 404; 422); `schemas/projects.py`, memory and SQL `ProjectRepository`, `ProjectService` (owner must exist), `api/projects.py`; 6 tests. Part 2 (PR #61, closed issue #24): `POST /tasks` (201, status defaults to `todo`; 404 unknown project; 422), `GET /tasks?status=` (filter; 422 unknown status); `schemas/tasks.py`, memory and SQL `TaskRepository` (`list_all(status)`), `TaskService` (project must exist), `api/tasks.py`; 6 tests. `client` fixture swaps user, project and task storage together; 90 tests | Learned: a second resource follows the same five steps (schema, repository, service, router, tests); the service checks a related row exists first, so the client gets 404 instead of a database error (the foreign key stays as a safety net); `id` and `created_at` come from the server, not the client; a query parameter is a function parameter, and its type gives 422 for bad values; building a query in pieces (`.where()` only when filtering); a test needs data that can fail it (one todo and one done task); every repository the app uses is swapped in tests, all of the same kind; `ON DELETE CASCADE` removes a project's tasks |
| 16 | Jan 1 | `mongosh` 2.14.4 installed (MongoDB Server 9.0 already running as a Windows service); `taskflow` Mongo database and `comments` collection created by the first insert; practised `insertOne`, `insertMany`, `find`, `updateOne` (`$set`), `countDocuments`; `docs/mongo-comments.md` (comment document shape, commands, notes in own words); PR #63 closed issue #25 | Learned: MySQL stores rows in tables with the same columns; MongoDB stores JSON-like documents in collections, and documents can have different fields; the database and collection are created on first insert; every document gets `_id` (an ObjectId); `$set` changes only the named fields and can add new ones; MongoDB has no foreign keys, so `task_id` is just a number and the app must check it; `mongosh` is to MongoDB what `mysql` is to MySQL; a program installed while PyCharm is open needs a PyCharm restart to be found on PATH |
| 17 | Jan 1 | `pymongo>=4.6` runtime dependency (4.20.3); `Comment.id` is now `str` (ObjectId as text); new `Activity` dataclass; `CommentRepository` and `ActivityRepository` Protocols; in-memory fakes and PyMongo repositories (`repositories/mongo/`, collections `comments` and `activity`); `mongo_database` test fixture on a separate `taskflow_test` database dropped after each test; 12 repository tests (`[memory]` and `[mongo]`); 102 tests | Learned: PyMongo is to MongoDB what SQLAlchemy is to MySQL (`insert_one`, `find`, `sort`); the ObjectId becomes a string at the repository edge, like `_to_domain` in SQL; MongoDB keeps dates to the millisecond, so the app cuts `created_at` to milliseconds; tests on a throwaway database keep real data safe; the same Protocol style lets a service use Mongo or the fake |
| 18 | Jan 1 | `db/mongo.py`: one shared `MongoClient` built from `Settings` (`MONGO_URL`, `MONGO_DB`; `tz_aware`, 3 s server timeout), like the SQLAlchemy engine; `get_mongo_database` dependency; `api/health.py`: `GET /health` (liveness) and `GET /health/ready` (readiness: `SELECT 1` on MySQL and `ping` on MongoDB, 503 if either is down); `db/checks.py`; `.env.example` explains each variable; the Mongo test fixture reuses the app's client; 5 new tests (ready 200, Mongo down 503, MySQL down 503, database name, `MONGO_DB` override); app started with uvicorn and `/health/ready` returned ok for both; 107 tests | Learned: one `Settings` class feeds both connections, so dev, CI and prod run the same code and only change the environment; a client or engine is created once and shared (connection pool); liveness = the process runs, readiness = it can reach what it needs; 503 tells a load balancer to stop sending traffic; catching the library's own error (`SQLAlchemyError`, `PyMongoError`) instead of a bare `except`; `dependency_overrides` can swap in a database that is down |
| 19 | Jan 1 | `POST /tasks/{id}/comments` (201; 404 unknown task or author; 422 empty or missing text), `GET /tasks/{id}/comments`, `GET /tasks/{id}/activity` (404 unknown task); `CommentService` checks the task and author in MySQL before writing to MongoDB; `TaskService` records `task_created` and `CommentService` records `comment_added`; `TaskRepository.get`; the `client` fixture's `[mysql]` run now uses MySQL plus MongoDB (`taskflow_test`); 10 new tests (20 runs); break-it: dropping the author check or the `task_created` entry fails the matching tests; 127 tests | Learned: one request can use two databases, each for the data it suits; without foreign keys the service is the only thing that stops a comment on a missing task or user; a nested route `/tasks/{task_id}/comments` shows the comment belongs to the task; a sync endpoint runs in FastAPI's thread pool, so a blocking PyMongo call does not stop other requests; `async def` only helps when every call inside awaits |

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
- [x] **Day 10:** API tests for users (happy path, 404, 409, 422)

## Week 3: SQL backend (MySQL 8)
- [x] **Day 11:** create the `taskflow` database and an app user (not root); write DDL for users, projects, tasks with foreign keys
- [x] **Day 12:** SQLAlchemy 2.0 models (`Mapped`, `mapped_column`); session factory
- [x] **Day 13:** SQL repositories behind the same interface; same tests pass
- [x] **Day 14:** Alembic setup and first migration
- [x] **Day 15:** projects and tasks with a foreign key; filter tasks by status (two sessions: projects, then tasks)
- [ ] **Carried from Week 2:** users update and delete (`PATCH /users/{id}` 200, `DELETE /users/{id}` 204), with tests; moved to Week 4

## Week 4: NoSQL backend (MongoDB)
- [ ] **Carried from Week 3:** users update and delete (`PATCH /users/{id}` 200, `DELETE /users/{id}` 204), with tests
- [x] **Day 16:** `taskflow` Mongo database; insert and query comments in mongosh
- [x] **Day 17:** Mongo repository for comments and activity (PyMongo or Motor)
- [x] **Day 18:** configuration for both databases through `.env`
- [x] **Day 19:** `POST /tasks/{id}/comments` and activity list; async where needed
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
- [x] Decide entity equality (all fields, as now, vs `id` only) when SQL repositories load tasks (Day 13): all fields, see Decision log
- [ ] Optional: mirror the board in Azure Boards (Week 6, alongside the Azure work)
- [ ] Chore: `ruff format` the older files (10 would be reformatted) in one `chore:` PR, then add `ruff format --check` to the checks
- [ ] CI (Week 6): the API tests now include `[mysql]` runs and `tests/integration/` needs MySQL; every test imports `Settings()` (via `main` -> `dependencies` -> `db/session`), so it needs `MYSQL_URL`. Give the CI job a MySQL service and `MYSQL_URL`, or mark and skip the MySQL runs there
- [ ] Decide before the cloud deploy (Week 6): keep or delete `db/schema.sql` (reference only since Day 14; Alembic creates the tables)
- [ ] Separate `taskflow_test` database for the `[mysql]` test runs, so real rows in `taskflow` cannot break tests such as the empty-list test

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
| Dec 17 | Week 1 pace check: keep Week 2 at normal pace, no pull-forward | All days delivered; consolidate before speeding up |
| Dec 17 | Track days as GitHub issues on a GitHub Project board, not Azure DevOps | Public next to the code for interviewers; PRs close issues automatically; no extra account. PLAN.md stays the source of truth |
| Dec 21 | FastAPI minimum raised from `>=0.115` to `>=0.168.0`; `pydantic[email]` added to runtime dependencies | Learner's choice after a PyCharm outdated-package warning; `EmailStr` needs the `email` extra |
| Dec 28 | Week 2 pace check: all days delivered (Days 6 to 10, every PR merged). Week 3 keeps its scope; one review session before Day 11 (no new code: explain the users API through router, service and repository); in Week 3 the learner attempts each step first and Claude writes code only after an attempt | Week 3 (MySQL, SQLAlchemy, Alembic) builds directly on the Day 8 and 9 layers |
| Dec 28 | Week 2 covered create and read for users; update and delete move to Week 3 | Kept Week 2 on schedule; the layers and test fixture make the two endpoints small additions |
| Dec 30 | Entities compare by all fields (frozen dataclass value equality), not by `id` only | A test can assert that a whole object survived a MySQL round trip; nothing in TaskFlow needs identity equality yet. Revisit if an identity map is needed |
| Dec 30 | In-memory email lookup is case-insensitive, matching MySQL's `utf8mb4_0900_ai_ci` `UNIQUE` email | Both storages must behave the same, because the same API tests run on both |
| Jan 1 | Week 3 pace check: Days 11 to 15 delivered; Day 15 took two sessions (projects, then tasks). Users update and delete, carried from Week 2, move to Week 4. Week 3 demo items done (same tests pass on MySQL, Alembic migration, tasks filtered by status) | Day 15 held two resources; splitting kept each part small. Carry, no new scope (Pace rules, Yellow) |
| Jan 1 | Tasks take an optional `status` on create (default `todo`); no task assignee yet | Without an update endpoint, the filter could not be tested with real data; assignee kept out to keep Day 15 small |
| Jan 1 | PyMongo (synchronous), not Motor or async | The rest of the app is synchronous (SQLAlchemy sessions, sync endpoints). Async only helps when every layer awaits; mixing would block the event loop. FastAPI runs sync endpoints in a thread pool, so they do not block each other |
| Jan 1 | `Comment.id` and `Activity.id` are `str` (MongoDB ObjectId as text); Mongo tests use a separate `taskflow_test` database | The domain describes the real data; a throwaway database keeps practice data and other local databases untouched |
| Jan 1 | Day 18 is config for both databases plus a readiness check, not a `DB_BACKEND` switch (tracker's original idea) | Issue #27 asks for both connections through `Settings`; MySQL and MongoDB hold different data, so both run at the same time instead of one replacing the other |
| Jan 1 | Creating a task writes to MySQL, then records `task_created` in MongoDB; no transaction across the two | Two databases cannot share one transaction. If MongoDB is down after the MySQL commit, the task exists without its activity entry; acceptable for a history log, and `/health/ready` reports MongoDB down |
