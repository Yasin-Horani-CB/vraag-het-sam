"""Composition root: builds the adapters and hands them to the routes as FastAPI dependencies.

Tests replace these dependencies with fakes through `app.dependency_overrides`.
"""

from functools import lru_cache

from sqlalchemy import Engine

from vraaghetsam.adapters.store.database import create_database_engine
from vraaghetsam.adapters.store.database_probe import SqlAlchemyDatabaseProbe
from vraaghetsam.config import get_settings
from vraaghetsam.ports.protocols import DatabaseProbe


@lru_cache
def get_engine() -> Engine:
    """One shared engine (and connection pool) per process.

    Built at startup (see `main.lifespan`), so a missing or malformed DATABASE_URL stops the app
    at once instead of failing later inside a request.
    """
    return create_database_engine(get_settings().database_url.get_secret_value())


def release_engine() -> None:
    """Close the pooled connections and forget the engine. Called at shutdown."""
    if get_engine.cache_info().currsize:
        get_engine().dispose()
    get_engine.cache_clear()


def get_database_probe() -> DatabaseProbe:
    return SqlAlchemyDatabaseProbe(get_engine())
