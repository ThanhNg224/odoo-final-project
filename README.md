# odoo-final-project
Odoo Bachelor Graduation final project - HUST

## Run locally

This repository contains custom modules for Odoo 17, not the upstream Odoo
server. Put a checkout of upstream Odoo 17.0 in `src/odoo`, create a local
`.venv`, and install the upstream requirements. Set up a local PostgreSQL
database and create an untracked `odoo.cfg` with your own connection details.
Include both `src/odoo/addons` and `local` in its `addons_path`.

Run `bash bin/linux/odoo.sh` on Linux or `bin\windows\odoo.bat` on Windows.
Both launchers accept normal Odoo arguments and optional `ODOO_PYTHON`,
`ODOO_ENTRYPOINT`, and `ODOO_CONFIG` overrides. Relative config and add-on
paths are resolved from this checkout. Logs are no longer removed at launch.

Run `python3 tools/check_addons.py` for a source-only Python, XML, CSV and manifest check.

Run `python3 tools/check_addons.py` for a source-only Python, XML, CSV and manifest check.
