"""Datetime helpers shared by the Mongo repositories."""

from datetime import UTC, datetime


def now_utc_ms() -> datetime:
    """Current UTC time, cut to milliseconds.

    MongoDB stores dates with millisecond precision. Cutting here means the object
    add() returns is exactly what a later read returns.
    """
    now = datetime.now(UTC)
    return now.replace(microsecond=now.microsecond // 1000 * 1000)


def as_utc(value: datetime) -> datetime:
    """Dates come back from MongoDB without a time zone unless the client is tz_aware.

    We always store UTC, so a date without a time zone is labelled UTC.
    """
    return value if value.tzinfo is not None else value.replace(tzinfo=UTC)
