"""YAS-37: the running API container answers GET /health with a working database."""

import os

import httpx
import pytest

pytestmark = pytest.mark.integration


def test_running_api_reports_a_healthy_database() -> None:
    base_url = os.environ.get("API_BASE_URL", "http://api:8000")

    response = httpx.get(f"{base_url}/health", timeout=10)

    assert response.status_code == 200
    assert response.json() == {"status": "ok", "database": "ok"}
