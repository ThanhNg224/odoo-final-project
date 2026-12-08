# HUST Garment

**An Odoo 17 add-on suite for a garment business**, created as a bachelor graduation project at HUST. The custom modules cover samples, orders, materials and stock, production, and user permissions.

## Module map

[HUST Garment](local/hust_garment/__manifest__.py) is the top-level app. Its manifest installs the supporting modules together.

| Add-on | Role |
| --- | --- |
| `garment_base` | Shared records, sequences, and back-office components |
| `garment_authorization` | User and group permissions |
| `garment_sample` and `garment_order` | Sample records and order workflows |
| `garment_inventory` and `garment_production` | Stock and material tracking, production workflows |

## Run locally

This repository contains the add-ons, not the upstream server or a database dump.

1. Check out **Odoo 17.0** under `src/odoo`, create `.venv`, and install the upstream requirements. Install the Python packages declared by the add-ons as well, including `xlsxwriter` and `reportlab`.
2. Set up a test PostgreSQL database. Create a local, untracked `odoo.cfg` with its connection details and an `addons_path` that includes both `src/odoo/addons` and `local`.
3. Start the server using the launcher below. In Odoo Apps, refresh the app list and install **HUST Garment** on the test database.

| Platform | From the repository root |
| --- | --- |
| Linux | `bash bin/linux/odoo.sh` |
| Windows Command Prompt | `bin\windows\odoo.bat` |

Both launchers forward Odoo arguments. Override the default paths with `ODOO_PYTHON`, `ODOO_ENTRYPOINT`, or `ODOO_CONFIG` when needed. On Linux, relative overrides resolve from the project root even when you start the launcher elsewhere. Use absolute overrides on Windows if launching from another directory.

## Verify without a server

```sh
python3 tools/check_addons.py
python3 -B -m unittest discover -s tools -p 'test_*.py'  # Linux launcher
```

The [checker](tools/check_addons.py) validates Python syntax, XML, CSV shape, and file references in add-on manifest data and demo lists. It does not install models or test transactions. The last maintenance pass exercised Linux argument handling with a local stand-in; a real Odoo/PostgreSQL setup and the Windows launcher were not run.

The [top-level Odoo manifest](local/hust_garment/__manifest__.py) credits **Phung Minh Chien** and identifies the add-on license.
