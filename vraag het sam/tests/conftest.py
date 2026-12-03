"""Shared pytest setup.

Integration tests need the Docker Compose stack. Without DATABASE_URL in the environment they are
skipped, so `uv run pytest` on a laptop only runs the unit tests.
"""

import os

import pytest


def pytest_collection_modifyitems(config: pytest.Config, items: list[pytest.Item]) -> None:
    if os.environ.get("DATABASE_URL"):
        return
    skip = pytest.mark.skip(
        reason="integration test: run with `docker compose --profile test run --rm test`"
    )
    for item in items:
        if "integration" in item.keywords:
            item.add_marker(skip)
