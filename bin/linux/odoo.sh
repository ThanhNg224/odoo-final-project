#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/../.." && pwd)"
PYTHON="${ODOO_PYTHON:-$ROOT/.venv/bin/python}"
ODOO="${ODOO_ENTRYPOINT:-$ROOT/src/odoo/odoo-bin}"
CONFIG="${ODOO_CONFIG:-$ROOT/odoo.cfg}"

# Preflight and Odoo must agree on the meaning of relative overrides.
cd -- "$ROOT"

for pair in "Python:$PYTHON" "Odoo:$ODOO" "Configuration:$CONFIG"; do
    if [[ ! -f "${pair#*:}" ]]; then
        printf '%s not found: %s\n' "${pair%%:*}" "${pair#*:}" >&2
        exit 1
    fi
done

if [[ ! -x "$PYTHON" ]]; then
    printf 'Python is not executable: %s\n' "$PYTHON" >&2
    exit 1
fi

# Execute the same file checked above, even when a relative override has no slash.
[[ "$PYTHON" = /* ]] || PYTHON="./$PYTHON"
exec "$PYTHON" "$ODOO" -c "$CONFIG" "$@"
