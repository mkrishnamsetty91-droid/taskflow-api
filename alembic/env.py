"""Alembic environment: how migrations connect to MySQL and find the TaskFlow models.

The URL comes from Settings (MYSQL_URL in .env), never from alembic.ini, so no
credentials are committed. It is passed straight to SQLAlchemy instead of through
config.set_main_option, because alembic.ini's parser treats "%" (used in
URL-encoded passwords) as a special character.
"""

from logging.config import fileConfig

from sqlalchemy import create_engine, pool

from alembic import context
from taskflow.config import Settings
from taskflow.db.models import Base

# The Alembic Config object: gives access to the values in alembic.ini.
config = context.config

# Set up Python logging from alembic.ini.
if config.config_file_name is not None:
    fileConfig(config.config_file_name)

# Every table the models define; autogenerate compares this with the database.
target_metadata = Base.metadata

url = Settings().mysql_url


def run_migrations_offline() -> None:
    """Offline mode (alembic upgrade --sql): write the SQL to the screen, no connection."""
    context.configure(
        url=url,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
    )

    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online() -> None:
    """Online mode: connect to MySQL and apply the migrations."""
    # NullPool: one connection for this run, closed at the end (no pool to keep)
    connectable = create_engine(url, poolclass=pool.NullPool)

    with connectable.connect() as connection:
        context.configure(connection=connection, target_metadata=target_metadata)

        with context.begin_transaction():
            context.run_migrations()


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
