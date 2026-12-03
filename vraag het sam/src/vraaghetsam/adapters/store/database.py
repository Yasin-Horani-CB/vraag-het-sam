"""Database engine for PostgreSQL (with pgvector), through SQLAlchemy Core and psycopg 3."""

from sqlalchemy import Engine, create_engine

CONNECT_TIMEOUT_SECONDS = 3


def create_database_engine(database_url: str) -> Engine:
    """Create a pooled engine. It connects lazily: nothing happens until the first query."""
    return create_engine(
        database_url,
        pool_pre_ping=True,
        connect_args={"connect_timeout": CONNECT_TIMEOUT_SECONDS},
    )
