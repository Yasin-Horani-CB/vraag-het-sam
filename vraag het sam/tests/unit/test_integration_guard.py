"""YAS-37 (review fix 2): required integration tests must fail, never skip silently.

Without DATABASE_URL the integration tests are skipped, so `uv run pytest` works on a laptop.
Where they are required (the compose `test` service, CI), REQUIRE_INTEGRATION=1 is set: then a
missing DATABASE_URL must make the run fail, so CI can never be green without testing anything.
"""

import os
import subprocess
import sys
from pathlib import Path

PROJECT = Path(__file__).resolve().parents[2]


def run_integration_tests(extra_env: dict[str, str]) -> subprocess.CompletedProcess[str]:
    env = {key: value for key, value in os.environ.items() if key != "DATABASE_URL"}
    env.update(extra_env)
    return subprocess.run(
        [sys.executable, "-m", "pytest", "-m", "integration", "-q", "-p", "no:cacheprovider"],
        cwd=PROJECT,
        env=env,
        capture_output=True,
        text=True,
        timeout=120,
        check=False,
    )


def test_required_integration_tests_fail_without_a_database_url() -> None:
    result = run_integration_tests({"REQUIRE_INTEGRATION": "1"})

    assert result.returncode != 0, "the run must fail, not skip:\n" + result.stdout
    assert "DATABASE_URL" in result.stdout + result.stderr
