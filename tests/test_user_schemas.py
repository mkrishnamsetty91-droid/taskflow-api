"""Unit tests for the user request and response schemas."""

from datetime import UTC, datetime
from typing import Any

import pytest
from pydantic import ValidationError

from taskflow.schemas.users import UserCreate, UserRead

VALID_NAME = "Ana"
VALID_EMAIL = "ana@example.com"
FIXED_TIME = datetime(2026, 1, 1, tzinfo=UTC)


# Test 1: valid input is accepted
def test_user_create_accepts_valid_input() -> None:
    # Act: build a UserCreate from VALID_NAME and VALID_EMAIL
    user = UserCreate(name=VALID_NAME, email=VALID_EMAIL)

    assert user.name == VALID_NAME
    assert user.email == VALID_EMAIL

# Test 2: each kind of invalid input raises ValidationError
@pytest.mark.parametrize(
    "data",
    [
        #one dict per case, for example:
        {"name": VALID_NAME, "email": "not-an-email"},          # bad email format
        {"name": "", "email": VALID_EMAIL},          # empty name
        {"name": "a" * 101, "email": VALID_EMAIL},   # name over 100 chars
        {"email": VALID_EMAIL},                      # missing name
        {"name": VALID_NAME},                                   # missing email

    ],
    ids=[
        # one short id per case, in the same order, for example:
        "bad-email",
        "empty-name",
        "name-too-long",
        "missing-name",
        "missing-email",
    ],
)
def test_user_create_rejects_invalid_input(data: dict[str, Any]) -> None:
    # Act + Assert: building UserCreate from `data` must raise ValidationError
    with pytest.raises(ValidationError):
        UserCreate(**data)


# Test 3: UserRead builds from complete data
def test_user_read_accepts_complete_data() -> None:
    # Act: build a UserRead with an id, VALID_NAME, VALID_EMAIL and FIXED_TIME

    user = UserRead(
        id=1,
        name=VALID_NAME,
        email=VALID_EMAIL,
        created_at=FIXED_TIME,
    )
    # Assert: the id and created_at hold what you passed in
    assert user.id == 1
    assert user.name == VALID_NAME
    assert user.email == VALID_EMAIL
    assert user.created_at == FIXED_TIME


# Test 4: UserRead without an id is rejected
def test_user_read_requires_id() -> None:
    # Act + Assert: UserRead.model_validate({...}) without "id" raises ValidationError
    with pytest.raises(ValidationError):
        UserRead.model_validate(
            {
                 "name": VALID_NAME,
                 "email": VALID_EMAIL,
                 "created_at": FIXED_TIME,
               }
        )
