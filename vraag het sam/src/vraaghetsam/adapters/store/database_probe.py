"""DatabaseProbe adapter: checks the database with `SELECT 1`."""

import logging

from sqlalchemy import Engine, text

logger = logging.getLogger(__name__)


class SqlAlchemyDatabaseProbe:
    """Implements `vraaghetsam.ports.protocols.DatabaseProbe` with a SQLAlchemy engine."""

    def __init__(self, engine: Engine) -> None:
        self._engine = engine

    def is_available(self) -> bool:
        try:
            with self._engine.connect() as connection:
                connection.execute(text("SELECT 1"))
        except Exception as error:
            # Log only the error type: driver messages can contain host names or user names.
            logger.warning("Database health check failed: %s", type(error).__name__)
            return False
        return True
