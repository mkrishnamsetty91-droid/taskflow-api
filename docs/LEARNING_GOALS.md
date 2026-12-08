# Learning goals

Check off a skill only after you can explain it in your own words and show it working in this repo.

## 1. Python craft
- [ ] Type hints on every function and class attribute
- [ ] Dataclasses (`frozen=True` where data should not change)
- [ ] Virtual environments and `pyproject.toml` packaging
- [ ] Editable install (`pip install -e ".[dev]"`)

## 2. Git and GitHub
- [ ] Branch, commit, push, and pull request workflow
- [ ] `.gitignore` and why secrets and `.venv` must not be committed
- [ ] Clear commit messages (`feat:`, `fix:`, `test:`, `docs:`, `chore:`)
- [ ] Resolve a merge conflict

## 3. API design (FastAPI and Pydantic v2)
- [ ] Routers and `include_router`
- [ ] Request and response schemas (Create and Read models)
- [ ] Correct status codes: 200, 201, 204, 404, 409, 422
- [ ] Dependency injection with `Depends`
- [ ] Auto-generated docs at `/docs`

## 4. Testing
- [ ] pytest basics: fixtures, parametrize, assertions
- [ ] TestClient for API tests
- [ ] Dependency overrides in tests
- [ ] Integration tests against real MySQL and MongoDB
- [ ] Test naming and organization by layer

## 5. SQL backend (MySQL 8)
- [ ] SELECT, JOIN, GROUP BY, and indexes
- [ ] SQLAlchemy 2.0 models (`Mapped`, `mapped_column`)
- [ ] Sessions and transactions (no leaks)
- [ ] Alembic migrations (`revision --autogenerate`, `upgrade head`)
- [ ] Foreign keys and `ON DELETE` behavior
- [ ] Avoiding N+1 queries (`selectinload` or `joinedload`)

## 6. NoSQL backend (MongoDB)
- [ ] Document modeling: embed vs reference
- [ ] CRUD in mongosh and in Python (PyMongo or Motor)
- [ ] ObjectId and string IDs
- [ ] Async basics and when to use `async def` in FastAPI

## 7. Architecture
- [ ] Layers: routers, services, repositories
- [ ] Repository pattern with an interface and multiple implementations
- [ ] Switching backends through configuration
- [ ] Architecture Decision Record (ADR) for the two-database choice

## 8. Containers and CI/CD
- [ ] Multi-stage Dockerfile and non-root user
- [ ] docker-compose for API, MySQL, and MongoDB
- [ ] GitHub Actions for lint, type check, and tests on pull requests
- [ ] Deploy on merge to main

## 9. Azure and infrastructure as code
- [ ] `az` CLI login, resource groups, budget alerts
- [ ] Azure Container Registry and Container Apps
- [ ] Azure Database for MySQL Flexible Server
- [ ] Cosmos DB for MongoDB API
- [ ] Bicep templates and `what-if`

## 10. SDET skills (bonus track)
- [ ] Test pyramid and test strategy
- [ ] Playwright UI tests with page objects
- [ ] Contract testing from OpenAPI
- [ ] Performance testing with Locust
- [ ] Flaky test handling and reporting
