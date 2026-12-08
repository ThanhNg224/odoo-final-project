#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/../.." && pwd)"
PYTHON="${ODOO_PYTHON:-$ROOT/.venv/bin/python}"
ODOO="${ODOO_ENTRYPOINT:-$ROOT/src/odoo/odoo-bin}"
CONFIG="${ODOO_CONFIG:-$ROOT/odoo.cfg}"

for pair in "Python:$PYTHON" "Odoo:$ODOO" "Configuration:$CONFIG"; do
    if [[ ! -f "${pair#*:}" ]]; then
        printf '%s not found: %s\n' "${pair%%:*}" "${pair#*:}" >&2
        exit 1
    fi
done

cd -- "$ROOT"
exec "$PYTHON" "$ODOO" -c "$CONFIG" "$@"
