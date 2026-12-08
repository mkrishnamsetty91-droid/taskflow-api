---
name: taskflow-write-tests
description: Write or review pytest tests for TaskFlow in the project's style (TestClient for API tests, in-memory repositories for speed, parametrize for edge cases). Use when adding tests, asking for test cases, or checking test coverage.
---

# TaskFlow test writing

## Where tests go
- `tests/unit/`: pure logic (domain rules, services). No HTTP, no database.
- `tests/api/`: HTTP tests with `TestClient`. Use the in-memory repositories unless the test is about the database.
- `tests/integration/`: real MySQL and MongoDB. Each test creates and removes its own data.

## Style rules
- One behavior per test. Name it by behavior: `test_create_user_returns_409_for_duplicate_email`.
- Arrange, act, assert. Keep each section obvious.
- Use fixtures for setup (`client`, `repo`, `sample_user`). Put shared fixtures in `tests/conftest.py`.
- Use `@pytest.mark.parametrize` for input variations (for example, invalid emails).
- Do not test private implementation details. Test the public behavior: status codes and response bodies.
- Never depend on test order. Never share state between tests.

## Minimum set for each endpoint
1. Happy path: the expected status and body.
2. Not found: 404 when the resource does not exist.
3. Validation: 422 for missing or invalid fields.
4. Conflict: 409 where a rule could be broken (for example, duplicate email).

## Example (API test)
```python
from fastapi.testclient import TestClient


def test_health_returns_ok(client: TestClient) -> None:
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}
```

## How to help the learner
- Ask the learner to write the test before reading the solution.
- Ask "what would break this test if the code were wrong?" for each test.
- Run `pytest -v` and read failures together. Explain the failure before changing code.
