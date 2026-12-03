"""Shared pytest setup.

Integration tests need the Docker Compose stack. Without DATABASE_URL in the environment they are
skipped, so `uv run pytest` on a laptop only runs the unit tests.

Where they are required (the compose `test` service sets REQUIRE_INTEGRATION=1), a missing
DATABASE_URL stops the run with an error instead, so a green run always means they really ran.
"""

import os

import pytest

INTEGRATION_COMMAND = "docker compose --profile test run --rm --build test"


@pytest.hookimpl(trylast=True)  # after `-m` has deselected items
def pytest_collection_modifyitems(config: pytest.Config, items: list[pytest.Item]) -> None:
    if os.environ.get("DATABASE_URL"):
        return
    integration_tests = [item for item in items if "integration" in item.keywords]
    if not integration_tests:
        return
    if os.environ.get("REQUIRE_INTEGRATION") == "1":
        raise pytest.UsageError(
            "REQUIRE_INTEGRATION=1, but DATABASE_URL is not set: the integration tests cannot run."
        )
    skip = pytest.mark.skip(reason=f"integration test: run with `{INTEGRATION_COMMAND}`")
    for item in integration_tests:
        item.add_marker(skip)
