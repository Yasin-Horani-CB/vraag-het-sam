"""YAS-37: the real PostgreSQL + pgvector database from Docker Compose."""

import os

import pytest
from sqlalchemy import text

from vraaghetsam.adapters.store.database import create_database_engine
from vraaghetsam.adapters.store.database_probe import SqlAlchemyDatabaseProbe

pytestmark = pytest.mark.integration


def test_probe_reports_the_compose_database_as_available() -> None:
    engine = create_database_engine(os.environ["DATABASE_URL"])

    assert SqlAlchemyDatabaseProbe(engine).is_available() is True


def test_probe_reports_an_unreachable_database_as_unavailable() -> None:
    engine = create_database_engine("postgresql+psycopg://nobody:wrong@127.0.0.1:1/nothing")

    assert SqlAlchemyDatabaseProbe(engine).is_available() is False


def test_pgvector_extension_is_installed() -> None:
    engine = create_database_engine(os.environ["DATABASE_URL"])

    with engine.connect() as connection:
        version = connection.execute(
            text("SELECT extversion FROM pg_extension WHERE extname = 'vector'")
        ).scalar()

    assert version is not None, "the pgvector extension must be created on first start"
