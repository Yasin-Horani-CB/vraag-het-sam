"""YAS-37 (review fix 1): the real wiring, settings → engine → probe → GET /health, without fakes.

`TestClient` used as a context manager runs the app's startup and shutdown, like uvicorn does.
The "unreachable" database is 127.0.0.1:1: the connection is refused at once, so no network is used.
"""

from collections.abc import Iterator
from pathlib import Path

import pytest
from fastapi.testclient import TestClient
from pydantic import ValidationError
from sqlalchemy.exc import ArgumentError

from vraaghetsam.api import dependencies
from vraaghetsam.api.main import create_app
from vraaghetsam.config import get_settings

UNREACHABLE_DATABASE = "postgresql+psycopg://nobody:wrong@127.0.0.1:1/nothing"


@pytest.fixture(autouse=True)
def fresh_wiring(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> Iterator[None]:
    """Start every test without cached settings or engine, and without a local .env file."""
    monkeypatch.chdir(tmp_path)
    get_settings.cache_clear()
    dependencies.get_engine.cache_clear()
    yield
    get_settings.cache_clear()
    dependencies.get_engine.cache_clear()


def test_health_uses_the_real_database_probe(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("DATABASE_URL", UNREACHABLE_DATABASE)

    with TestClient(create_app()) as client:
        response = client.get("/health")

    assert response.status_code == 503
    assert response.json() == {"status": "unavailable", "database": "unavailable"}


def test_app_refuses_to_start_without_a_database_url(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("DATABASE_URL", raising=False)

    with pytest.raises(ValidationError), TestClient(create_app()):
        pass


def test_app_refuses_to_start_with_a_malformed_database_url(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setenv("DATABASE_URL", "not a database url")

    with pytest.raises(ArgumentError), TestClient(create_app()):
        pass


def test_app_creates_the_engine_at_startup_and_releases_it_at_shutdown(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setenv("DATABASE_URL", UNREACHABLE_DATABASE)

    with TestClient(create_app()):
        assert dependencies.get_engine.cache_info().currsize == 1, "engine built at startup"

    assert dependencies.get_engine.cache_info().currsize == 0, "engine released at shutdown"
