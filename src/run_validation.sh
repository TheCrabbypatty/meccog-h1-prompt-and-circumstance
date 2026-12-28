#!/usr/bin/env bash
set -euo pipefail

REPO_ROOT="$(cd "$(dirname "$0")/.." && pwd)"
SUBMISSION="${1:-$REPO_ROOT/h1-submission.xlsx}"
VALIDATOR="$REPO_ROOT/official/validate_submission.py"

if python3 -c "import openpyxl" >/dev/null 2>&1; then
  PY_CMD=(python3)
elif command -v uv >/dev/null 2>&1; then
  PY_CMD=(uv run --offline --with openpyxl python3)
elif [ -x "$HOME/.local/bin/uv" ]; then
  PY_CMD=("$HOME/.local/bin/uv" run --offline --with openpyxl python3)
else
  echo "Error: openpyxl is not installed in python3 and uv was not found." >&2
  exit 2
fi

rc=0
echo "=== Standard validation: $SUBMISSION ==="
"${PY_CMD[@]}" "$VALIDATOR" "$SUBMISSION" || rc=$?

echo ""
echo "=== Strict validation (--strict): $SUBMISSION ==="
"${PY_CMD[@]}" "$VALIDATOR" --strict "$SUBMISSION" || rc=$?

exit "$rc"
