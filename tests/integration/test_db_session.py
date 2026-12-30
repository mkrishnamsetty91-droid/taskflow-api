"""Smoke tests against the real MySQL database (needs MySQL running and MYSQL_URL in .env).

Integration tests live in tests/integration/, apart from the fast in-memory tests.
"""

from sqlalchemy import text

from taskflow.db.session import SessionLocal


def test_session_can_query_mysql() -> None:
    with SessionLocal() as session:
        result = session.execute(text("SELECT 1")).scalar_one()

    assert result == 1


def test_session_connects_as_app_user_not_root() -> None:
    with SessionLocal() as session:
        user = session.execute(text("SELECT CURRENT_USER()")).scalar_one()

    assert user.startswith("taskflow_app@")
