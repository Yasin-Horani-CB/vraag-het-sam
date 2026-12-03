"""Port interfaces. The core depends on these, never on a concrete adapter."""

from typing import Protocol


class DatabaseProbe(Protocol):
    """Tells whether the database answers. Used by `GET /health`."""

    def is_available(self) -> bool:
        """Return True when a trivial query succeeds, False otherwise. Must not raise."""
        ...
