"""YAS-37: GET /health reports whether the API and its database work.

The database is replaced by a fake probe, so these tests need no database.
"""

import pytest
from fastapi.testclient import TestClient

from vraaghetsam.api.dependencies import get_database_probe
from vraaghetsam.api.main import create_app


class FakeDatabaseProbe:
    def __init__(self, available: bool) -> None:
        self.available = available
        self.calls = 0

    def is_available(self) -> bool:
        self.calls += 1
        return self.available


class BrokenDatabaseProbe:
    def is_available(self) -> bool:
        raise RuntimeError("connection failed: password=s3cret host=db")


def client_with(probe: object) -> TestClient:
    app = create_app()
    app.dependency_overrides[get_database_probe] = lambda: probe
    return TestClient(app)


def test_health_is_ok_when_the_database_is_available() -> None:
    probe = FakeDatabaseProbe(available=True)

    response = client_with(probe).get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok", "database": "ok"}
    assert probe.calls == 1, "the health check must really ask the database"


def test_health_is_503_when_the_database_is_unavailable() -> None:
    response = client_with(FakeDatabaseProbe(available=False)).get("/health")

    assert response.status_code == 503
    assert response.json() == {"status": "unavailable", "database": "unavailable"}


def test_health_does_not_leak_error_details_when_the_check_crashes() -> None:
    response = client_with(BrokenDatabaseProbe()).get("/health")

    assert response.status_code == 503
    assert response.json() == {"status": "unavailable", "database": "unavailable"}
    assert "s3cret" not in response.text


def test_creating_the_app_needs_no_database_settings(monkeypatch: pytest.MonkeyPatch) -> None:
    """Building the app (not starting it) must not read settings, so unit tests can use fakes."""
    monkeypatch.delenv("DATABASE_URL", raising=False)

    response = TestClient(create_app()).get("/openapi.json")

    assert response.status_code == 200
    assert "/health" in response.json()["paths"]
