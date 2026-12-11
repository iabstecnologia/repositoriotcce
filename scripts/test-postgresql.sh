#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)"
PYTHON="$ROOT_DIR/.venv/bin/python"

if [[ -z "${TEST_DATABASE_URL:-}" ]]; then
    echo "Defina TEST_DATABASE_URL para a role PostgreSQL exclusiva de testes." >&2
    exit 2
fi

if [[ ! -x "$PYTHON" ]]; then
    echo "Ambiente virtual não encontrado em .venv/bin/python." >&2
    exit 2
fi

exec "$PYTHON" "$ROOT_DIR/manage.py" \
    test \
    --settings=repositoriotcce.settings_test \
    "$@"
