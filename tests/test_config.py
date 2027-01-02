"""Unit tests for Settings (src/taskflow/config.py)."""

import pytest
from pydantic import ValidationError

from taskflow.config import Settings

# Isolation rule for every test in this file:
#   create settings with Settings(_env_file=None)
# so your local .env file is ignored. Otherwise the tests pass on your laptop
# and fail in CI, where no .env exists.


@pytest.fixture
def required_env(monkeypatch: pytest.MonkeyPatch) -> None:
    """Set the two required variables so a test can focus on one behaviour."""
    monkeypatch.setenv("MYSQL_URL", "localhost-mysql")
    monkeypatch.setenv("MONGO_URL", "localhost-mongo")
    monkeypatch.delenv("MONGO_DB", raising=False)
    monkeypatch.delenv("LOG_LEVEL", raising=False)



def test_settings_reads_required_values_from_environment(required_env: None) -> None:
    # Act: create the settings (see the isolation rule above)
    settings = Settings(_env_file=None)
    # Assert: mysql_url and mongo_url equal the values the fixture set
    assert settings.mysql_url == "localhost-mysql"
    assert settings.mongo_url == "localhost-mongo"



def test_settings_uses_defaults_for_optional_values(required_env: None) -> None:
    # Act: create the settings
    settings = Settings(_env_file=None)
    # Assert: mongo_db == "taskflow" and log_level == "INFO"
    assert settings.mongo_db == "taskflow"
    assert settings.log_level == "INFO"




def test_env_var_overrides_default_log_level(
    required_env: None, monkeypatch: pytest.MonkeyPatch
) -> None:
    # Arrange: set LOG_LEVEL to "DEBUG"
    monkeypatch.setenv("LOG_LEVEL", "DEBUG")
    # Act: create the settings
    settings = Settings(_env_file=None)
    # Assert: log_level == "DEBUG"
    assert settings.log_level == "DEBUG"



@pytest.mark.parametrize("missing_var", ["MYSQL_URL", "MONGO_URL"])
def test_settings_raises_when_required_var_missing(
    missing_var: str, required_env: None, monkeypatch: pytest.MonkeyPatch
) -> None:
    # Arrange: remove missing_var from the environment
    monkeypatch.delenv(missing_var, raising=False)
    # Act and assert: creating the settings raises ValidationError
    with pytest.raises(ValidationError):
        Settings(_env_file=None)




def test_env_var_overrides_default_mongo_db(
    required_env: None, monkeypatch: pytest.MonkeyPatch
) -> None:
    # Same code, different database: dev, CI and prod only change the environment.
    monkeypatch.setenv("MONGO_DB", "taskflow_ci")

    settings = Settings(_env_file=None)

    assert settings.mongo_db == "taskflow_ci"
