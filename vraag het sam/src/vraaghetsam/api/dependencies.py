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
    """One shared engine (and connection pool) per process, created on first use."""
    return create_database_engine(get_settings().database_url.get_secret_value())


def get_database_probe() -> DatabaseProbe:
    return SqlAlchemyDatabaseProbe(get_engine())
