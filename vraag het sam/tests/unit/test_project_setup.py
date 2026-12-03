"""YAS-37: container setup, configuration, CI and README follow the project rules.

These tests read the project files. They guard the rules from ADR-005 and the Implementation Plan:
pinned images, a non-root container, no secrets in git or in the image, CI on every pull request.
They parse the files instead of searching for text, so a commented-out line does not count.
"""

import re
import subprocess
from pathlib import Path

import yaml

PROJECT = Path(__file__).resolve().parents[2]  # the code folder "vraag het sam"
REPO = PROJECT.parent
EXACT_VERSION = re.compile(r":[^:\s]*\d+\.\d+\.\d+")  # e.g. :3.12.16-slim, :0.13.12, :0.8.7-pg17
INTEGRATION_TESTS = "docker compose --profile test run --rm --build test"


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def dockerfile_stages() -> dict[str, dict]:
    """Stage name → {"image": the FROM reference, "instructions": [non-comment lines]}."""
    stages: dict[str, dict] = {}
    current: dict | None = None
    for raw in read(PROJECT / "Dockerfile").splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        start = re.match(r"^FROM\s+(\S+)(?:\s+AS\s+(\S+))?", line, flags=re.IGNORECASE)
        if start:
            current = {"image": start.group(1), "instructions": []}
            stages[start.group(2) or f"stage-{len(stages)}"] = current
        if current is not None:
            current["instructions"].append(line)
    return stages


def users(stage: dict) -> list[str]:
    return [line.split()[1] for line in stage["instructions"] if line.upper().startswith("USER ")]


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


def ci_commands() -> list[str]:
    """Every shell command the CI workflow really runs (comments removed)."""
    workflow = yaml.safe_load(read(REPO / ".github" / "workflows" / "ci.yml"))
    commands = []
    for job in workflow["jobs"].values():
        for step in job["steps"]:
            for line in step.get("run", "").splitlines():
                command = line.split("#", 1)[0].strip()
                if command:
                    commands.append(command)
    return commands


# --- Dockerfile ---------------------------------------------------------------------------------


def test_every_base_image_is_pinned_to_an_exact_version() -> None:
    stages = dockerfile_stages()
    images = [stage["image"] for stage in stages.values() if stage["image"] not in stages]

    assert images, "the Dockerfile needs at least one FROM line with a real image"
    for image in images:
        assert EXACT_VERSION.search(image), f"pin an exact version (x.y.z) for {image}"


def test_runtime_is_the_default_stage_and_runs_as_non_root_with_a_healthcheck() -> None:
    stages = dockerfile_stages()

    assert list(stages)[-1] == "runtime", "the last stage is what `docker build` produces"
    runtime = stages["runtime"]
    assert users(runtime), "the runtime stage must switch to a non-root USER itself"
    user = users(runtime)[-1].split(":")[0]  # USER may be "name:group" or "uid:gid"
    assert user not in {"root", "0"}, "the final image must not run as root"
    healthchecks = [line for line in runtime["instructions"] if line.startswith("HEALTHCHECK")]
    assert healthchecks and "/health" in " ".join(runtime["instructions"])


def test_api_image_uses_python_312_slim() -> None:
    images = [stage["image"] for stage in dockerfile_stages().values()]

    assert any(re.fullmatch(r"python:3\.12\.\d+-slim", image) for image in images)


# --- docker-compose.yml -------------------------------------------------------------------------


def test_compose_has_an_api_and_an_exactly_pinned_pgvector_database() -> None:
    services = compose()["services"]

    assert {"api", "db"} <= services.keys()
    db_image = services["db"]["image"]
    assert db_image.startswith("pgvector/pgvector:")
    assert EXACT_VERSION.search(db_image), f"pin an exact version for {db_image}"
    assert "healthcheck" in services["db"]


def test_compose_publishes_ports_on_localhost_only() -> None:
    for name, service in compose()["services"].items():
        for port in service.get("ports", []):
            assert str(port).startswith("127.0.0.1:"), f"{name} publishes {port} to the network"


def test_api_starts_only_after_the_database_is_healthy() -> None:
    api = compose()["services"]["api"]

    assert api["depends_on"]["db"]["condition"] == "service_healthy"


def test_compose_takes_the_database_password_from_env_only() -> None:
    services = compose()["services"]

    assert services["db"]["environment"]["POSTGRES_PASSWORD"].startswith("${POSTGRES_PASSWORD")
    assert "${POSTGRES_PASSWORD" in services["api"]["environment"]["DATABASE_URL"]


def test_compose_test_service_requires_its_integration_tests() -> None:
    test = compose()["services"]["test"]

    assert "test" in test["profiles"], "the test service must only start on request"
    assert test["depends_on"]["db"]["condition"] == "service_healthy"
    assert test["depends_on"]["api"]["condition"] == "service_healthy"
    assert str(test["environment"]["REQUIRE_INTEGRATION"]) == "1", "skipping must fail the run"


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


def test_dockerignore_also_excludes_secrets_and_caches_in_subfolders() -> None:
    """A pattern like `.env` only matches the root of the build context; `**/` matches any depth."""
    patterns = set(read(PROJECT / ".dockerignore").split())

    for pattern in ["**/.env", "**/__pycache__", "**/*.pyc", "**/.pytest_cache", "**/.ruff_cache"]:
        assert pattern in patterns, f".dockerignore needs {pattern}"


# --- CI and README ------------------------------------------------------------------------------


def test_ci_runs_lint_and_all_tests_on_every_pull_request() -> None:
    workflow = yaml.safe_load(read(REPO / ".github" / "workflows" / "ci.yml"))
    triggers = workflow.get("on", workflow.get(True))  # YAML 1.1 reads the key `on` as True
    commands = ci_commands()

    assert "pull_request" in triggers
    for expected in [
        "uv sync --locked",
        "uv run ruff check",
        "uv run ruff format --check",
        "uv run pytest",
        "docker compose up -d --build --wait",
        INTEGRATION_TESTS,
    ]:
        assert any(command.startswith(expected) for command in commands), f"CI must run {expected}"


def test_readme_explains_how_to_start_and_how_to_test() -> None:
    readme = read(PROJECT / "README.md")

    assert "docker compose up -d --build --wait" in readme
    assert "uv run pytest" in readme
    assert INTEGRATION_TESTS in readme
