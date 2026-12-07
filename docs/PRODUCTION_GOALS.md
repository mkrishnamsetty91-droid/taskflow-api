# Production goals (definition of done)

TaskFlow is "production-ready" when every item below is true and can be shown in the repo.

## Code quality
- [ ] `ruff check` and `ruff format --check` pass
- [ ] `mypy` passes on `src/`
- [ ] pre-commit hooks installed and passing
- [ ] No function longer than about 40 lines without a reason
- [ ] No business logic in route handlers

## Reliability
- [ ] Consistent error response shape for all 4xx and 5xx errors
- [ ] No stack traces returned to clients
- [ ] Database errors mapped to clear HTTP responses
- [ ] Health endpoint checks the app and database connectivity

## Configuration and secrets
- [ ] All settings come from environment variables (pydantic-settings)
- [ ] `.env.example` documents every variable
- [ ] No secrets in git history (verified by search)

## Observability
- [ ] Structured JSON logs
- [ ] Request ID on every request and in every log line
- [ ] Log levels configurable through settings

## Testing
- [ ] Unit tests for domain and service logic
- [ ] API tests for every endpoint (happy path, 404, 422, 409)
- [ ] Integration tests against real MySQL and MongoDB
- [ ] Coverage report generated; threshold set (start at 70%)
- [ ] Test suite runs in under 2 minutes locally

## Delivery
- [ ] Docker image builds; runs as non-root
- [ ] docker-compose starts API, MySQL, and MongoDB
- [ ] CI runs lint, type check, and tests on every pull request
- [ ] Merge to main triggers deploy to Azure
- [ ] Infrastructure defined in Bicep; `what-if` clean

## Documentation
- [ ] README: what it is, how to run, how to test
- [ ] ADR for major decisions
- [ ] Test strategy written
- [ ] Interview walkthrough written (2 minutes, with trade-offs)
