#!/bin/sh
# Audit every locked package (runtime and dev tools, every platform) for known vulnerabilities,
# against PyPI and against OSV. Used by CI (job "Dependency audit") and locally (see README).
#
# Run `uv sync --locked` first: that step verifies every package hash. pip-audit does not; with
# --require-hashes it only checks that a hash is present.
#
# Usage: sh scripts/audit-dependencies.sh [requirements-file]
#
# Accepting a vulnerability that has no fix yet: add `--ignore-vuln <ID>` to both pip-audit lines
# below, with a comment, and add the ID to the Risk Register in the vault (a test checks this).
set -eu

requirements="${1:-${TMPDIR:-/tmp}/vraaghetsam-requirements.txt}"

uv export --locked --all-groups --no-emit-project --format requirements-txt -q -o "$requirements"

# uv keeps platform markers, such as `; sys_platform == 'win32'`. On the Linux runner, pip-audit
# would skip those packages without a warning. Drop the markers, so every locked package counts.
sed -i -E 's/ ; [^\\]*\\$/ \\/' "$requirements"

for service in pypi osv; do
  echo "pip-audit against $service:"
  uv run pip-audit --strict --disable-pip --require-hashes --vulnerability-service "$service" \
    -r "$requirements"
done
