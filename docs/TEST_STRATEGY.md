# Test strategy

TaskFlow follows the test pyramid. Most tests are fast and isolated. Few tests are slow and end to end.

| Layer | Folder | Speed | What it covers | Tools |
|---|---|---|---|---|
| Unit | tests/unit/ | very fast | domain rules, service logic | pytest |
| API | tests/api/ | fast | HTTP status codes, validation, responses (in-memory repositories) | pytest, TestClient |
| Integration | tests/integration/ | slower | real MySQL and MongoDB; migrations; queries | pytest, docker-compose |
| UI (bonus) | tests/e2e/ | slowest | the task board in a browser | Playwright |
| Contract (bonus) | tests/contract/ | fast | responses match the OpenAPI schema | Schemathesis |
| Performance (bonus) | tests/perf/ | separate job | latency under load (p95 target) | Locust |

## Rules
- Tests must be independent. Each test creates its own data and cleans up.
- No real network calls to external services.
- A failing test gets fixed or removed. Do not leave it skipped without a reason and a ticket in PLAN.md.
- Flaky tests get a `@pytest.mark.flaky` reason, are quarantined, and are reported weekly.
- Name tests by behavior: `test_create_user_returns_409_for_duplicate_email`.

## Commands (once the layers exist)
```powershell
pytest tests/unit -v
pytest tests/api -v
pytest tests/integration -v      # needs MySQL and MongoDB running
pytest --cov=taskflow            # coverage report
```
