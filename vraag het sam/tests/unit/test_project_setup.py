"""YAS-37: container setup, configuration, CI and README follow the project rules.

These tests read the project files. They guard the rules from ADR-005 and the Implementation Plan:
pinned images, a non-root container, no secrets in git or in the image, CI on every pull request.
"""

import re
import subprocess
from pathlib import Path

import yaml

PROJECT = Path(__file__).resolve().parents[2]  # the code folder "vraag het sam"
REPO = PROJECT.parent


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def compose() -> dict:
    return yaml.safe_load(read(PROJECT / "docker-compose.yml"))


def env_example() -> dict[str, str]:
    values = {}
    for line in read(PROJECT / ".env.example").splitlines():
        line = line.strip()
        if line and not line.startswith("#"):
            key, _, value = line.partition("=")
            values[key.strip()] = value.strip()
    return values


# --- Dockerfile ---------------------------------------------------------------------------------


def test_every_base_image_is_pinned() -> None:
    dockerfile = read(PROJECT / "Dockerfile")
    stage_names = set(re.findall(r"^FROM\s+\S+\s+AS\s+(\S+)", dockerfile, flags=re.MULTILINE))
    references = re.findall(r"^FROM\s+(\S+)", dockerfile, flags=re.MULTILINE)
    images = [reference for reference in references if reference not in stage_names]

    assert images, "the Dockerfile needs at least one FROM line with a real image"
    for image in images:
        assert ":" in image and not image.endswith(":latest"), f"pin a version for {image}"


def test_api_image_uses_python_312_and_runs_as_non_root_with_a_healthcheck() -> None:
    dockerfile = read(PROJECT / "Dockerfile")

    assert re.search(r"^FROM python:3\.12[\w.]*-slim", dockerfile, flags=re.MULTILINE)
    users = re.findall(r"^USER\s+(\S+)", dockerfile, flags=re.MULTILINE)
    assert users and users[-1] not in {"root", "0"}, "the final image must not run as root"
    assert "HEALTHCHECK" in dockerfile
    assert "/health" in dockerfile


# --- docker-compose.yml -------------------------------------------------------------------------


def test_compose_has_an_api_and_a_pinned_pgvector_database() -> None:
    services = compose()["services"]

    assert {"api", "db"} <= services.keys()
    db_image = services["db"]["image"]
    assert db_image.startswith("pgvector/pgvector:")
    assert not db_image.endswith(":latest")
    assert "healthcheck" in services["db"]


def test_api_starts_only_after_the_database_is_healthy() -> None:
    api = compose()["services"]["api"]

    assert api["depends_on"]["db"]["condition"] == "service_healthy"


def test_compose_takes_the_database_password_from_env_only() -> None:
    services = compose()["services"]

    assert services["db"]["environment"]["POSTGRES_PASSWORD"].startswith("${POSTGRES_PASSWORD")
    assert "${POSTGRES_PASSWORD" in services["api"]["environment"]["DATABASE_URL"]


def test_compose_has_a_test_service_for_the_integration_tests() -> None:
    test = compose()["services"]["test"]

    assert "test" in test["profiles"], "the test service must only start on request"
    assert test["depends_on"]["db"]["condition"] == "service_healthy"


# --- configuration and secrets ------------------------------------------------------------------


def test_env_example_lists_the_settings_without_real_secrets() -> None:
    values = env_example()

    assert "POSTGRES_PASSWORD" in values
    assert values["POSTGRES_PASSWORD"] in {"", "change-me"}
    for key, value in values.items():
        if "KEY" in key or "TOKEN" in key:
            assert value == "", f"{key} must be empty in .env.example"


def test_env_file_is_kept_out_of_git_and_out_of_the_image() -> None:
    assert ".env" in read(PROJECT / ".dockerignore").split()
    ignored = subprocess.run(
        ["git", "check-ignore", "-q", str(PROJECT / ".env")], cwd=REPO, check=False
    )
    assert ignored.returncode == 0, ".env must be ignored by git"


# --- CI and README ------------------------------------------------------------------------------


def test_ci_runs_lint_and_tests_on_every_pull_request() -> None:
    workflow_text = read(REPO / ".github" / "workflows" / "ci.yml")
    workflow = yaml.safe_load(workflow_text)
    triggers = workflow.get("on", workflow.get(True))  # YAML 1.1 reads the key `on` as True

    assert "pull_request" in triggers
    assert "ruff check" in workflow_text
    assert "ruff format --check" in workflow_text
    assert "pytest" in workflow_text
    assert "docker compose --profile test run --rm test" in workflow_text


def test_readme_explains_how_to_start_and_how_to_test() -> None:
    readme = read(PROJECT / "README.md")

    assert "docker compose up" in readme
    assert "uv run pytest" in readme
    assert "docker compose --profile test run --rm test" in readme
