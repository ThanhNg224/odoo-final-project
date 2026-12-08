"""Check source syntax and manifest file references without a running Odoo."""
import ast
import csv
from pathlib import Path
from xml.etree import ElementTree

root = Path(__file__).resolve().parents[1] / "local"
counts = dict(python=0, xml=0, manifest=0, csv=0)
for source in sorted(root.rglob("*.py")):
    text = source.read_text(encoding="utf-8-sig")
    ast.parse(text, filename=str(source))
    counts["python"] += 1
    if source.name != "__manifest__.py":
        continue
    manifest = ast.literal_eval(text)
    if not isinstance(manifest.get("depends"), list):
        raise ValueError(f"{source}: expected a module dependency list")
    for filename in manifest.get("data", []) + manifest.get("demo", []):
        if not (source.parent / filename).is_file():
            raise FileNotFoundError(f"{source}: missing {filename}")
    counts["manifest"] += 1
for source in sorted(root.rglob("*.xml")):
    ElementTree.parse(source)
    counts["xml"] += 1
for source in sorted(root.rglob("*.csv")):
    with source.open(encoding="utf-8-sig", newline="") as stream:
        rows = [row for row in csv.reader(stream) if row]
    if not rows or any(len(row) != len(rows[0]) for row in rows):
        raise ValueError(f"{source}: missing header or inconsistent row sizes")
    counts["csv"] += 1
print("Checked:", counts)
