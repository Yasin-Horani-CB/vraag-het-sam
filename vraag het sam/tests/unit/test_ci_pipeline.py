"""YAS-70: the CI pipeline also guards the packages, and no CI step can pass silently.

The workflow is parsed, so a commented-out command does not count.
"""

import tomllib
from pathlib import Path

import yaml

PROJECT = Path(__file__).resolve().parents[2]  # the code folder "vraag het sam"
REPO = PROJECT.parent
AUDIT_JOB = "Dependency audit"


def workflow() -> dict:
    return yaml.safe_load((REPO / ".github" / "workflows" / "ci.yml").read_text(encoding="utf-8"))


def triggers() -> dict:
    parsed = workflow()
    return parsed.get("on", parsed.get(True))  # YAML 1.1 reads the key `on` as True


def jobs_by_name() -> dict[str, dict]:
    return {job.get("name", key): job for key, job in workflow()["jobs"].items()}


def run_commands(job: dict) -> list[str]:
    commands = []
    for step in job["steps"]:
        for line in step.get("run", "").splitlines():
            command = line.split("#", 1)[0].strip()
            if command:
                commands.append(command)
    return commands


def test_ci_checks_that_the_lock_file_matches_pyproject() -> None:
    commands = [command for job in jobs_by_name().values() for command in run_commands(job)]

    assert any(command.startswith("uv lock --check") for command in commands)


def test_dependency_audit_job_checks_every_locked_package() -> None:
    commands = run_commands(jobs_by_name()[AUDIT_JOB])

    exports = [command for command in commands if command.startswith("uv export --locked")]
    assert exports, "audit the exact versions from uv.lock"
    assert "--all-groups" in exports[0], "audit the dev tools too: CI runs them"
    audits = [command for command in commands if command.startswith("uv run pip-audit")]
    assert audits, "the job must run pip-audit"
    for audit in audits:
        assert "--strict" in audit and "-r" in audit.split(), audit


def vulnerability_service(audit: str) -> str:
    words = audit.split()
    for flag in ("--vulnerability-service", "-s"):
        if flag in words:
            return words[words.index(flag) + 1].lower()
    return "pypi"  # the pip-audit default


def test_dependency_audit_asks_both_pypi_and_osv() -> None:
    commands = run_commands(jobs_by_name()[AUDIT_JOB])
    audits = [command for command in commands if command.startswith("uv run pip-audit")]

    services = {vulnerability_service(audit) for audit in audits}
    assert services >= {"pypi", "osv"}, (
        f"audits ask only {sorted(services)}: PyPI also checks that the locked hashes are "
        "the real ones, OSV adds the GitHub advisories"
    )


def test_dependency_audit_also_runs_weekly_and_on_demand() -> None:
    on = triggers()

    assert "workflow_dispatch" in on, "start the audit by hand from the Actions tab"
    assert on["schedule"] and on["schedule"][0]["cron"], "a weekly run finds new vulnerabilities"


def test_pip_audit_is_a_locked_dev_dependency() -> None:
    pyproject = tomllib.loads((PROJECT / "pyproject.toml").read_text(encoding="utf-8"))

    assert any(req.startswith("pip-audit") for req in pyproject["dependency-groups"]["dev"])


def test_no_ci_step_can_pass_silently() -> None:
    for name, job in jobs_by_name().items():
        assert not job.get("continue-on-error"), f"{name}: continue-on-error hides failures"
        assert str(job.get("if", "")).strip().lower() != "false", f"{name} never runs"
        for step in job["steps"]:
            label = step.get("name", step.get("run", step.get("uses")))
            assert not step.get("continue-on-error"), f"{label}: continue-on-error hides failures"
            condition = str(step.get("if", "")).replace(" ", "").lower()
            assert condition not in {"false", "${{false}}"}, f"{label} never runs"
        for command in run_commands(job):
            squeezed = command.replace(" ", "")
            assert not squeezed.endswith(("||true", "||exit0", "||:")), (
                f"{name}: `{command}` ignores its own failure"
            )


def test_readme_explains_how_to_run_the_dependency_audit() -> None:
    readme = (PROJECT / "README.md").read_text(encoding="utf-8")

    assert "uv run pip-audit" in readme
