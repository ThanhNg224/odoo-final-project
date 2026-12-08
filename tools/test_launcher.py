"""Exercise the Linux launcher using temporary files, without an Odoo server."""
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

LAUNCHER = Path(__file__).resolve().parents[1] / "bin/linux/odoo.sh"


class LauncherTests(unittest.TestCase):
    def setUp(self):
        scratch = tempfile.TemporaryDirectory(prefix="odoo launcher ")
        self.addCleanup(scratch.cleanup)
        self.caller = Path(scratch.name) / "caller"
        self.caller.mkdir()
        self.root = Path(scratch.name) / "test project"
        self.launcher = self.root / "bin/linux/odoo.sh"
        self.launcher.parent.mkdir(parents=True)
        shutil.copyfile(LAUNCHER, self.launcher)
        self.python = self.root / ".venv/bin/python"
        self.python.parent.mkdir(parents=True)
        self.python.symlink_to(sys.executable)
        self.entrypoint = self.root / "src/odoo/odoo-bin"
        self.entrypoint.parent.mkdir(parents=True)
        self.entrypoint.write_text(
            "from pathlib import Path\n"
            "import json, sys\n"
            "assert Path(sys.argv[2]).is_file()\n"
            "print(json.dumps({'argv': sys.argv[1:], 'cwd': str(Path.cwd())}))\n"
            "if '--stop-test' in sys.argv: sys.exit(37)\n",
            encoding="utf-8",
        )
        self.config = self.root / "odoo.cfg"
        self.config.touch()

    def launch(self, *args, **overrides):
        env = {key: value for key, value in os.environ.items() if not key.startswith("ODOO_")}
        env.update(overrides)
        return subprocess.run(
            ["bash", str(self.launcher), *args], cwd=self.caller, env=env,
            capture_output=True, text=True, check=False,
        )

    def test_default_paths_and_arguments_from_another_directory(self):
        result = self.launch("--database", "test with spaces", "--stop-test")
        self.assertEqual(result.returncode, 37, result.stderr)
        self.assertEqual(json.loads(result.stdout), {
            "argv": ["-c", str(self.config), "--database", "test with spaces", "--stop-test"],
            "cwd": str(self.root),
        })

    def test_relative_overrides_resolve_from_project_root(self):
        config = self.root / "config with spaces.cfg"
        config.touch()
        result = self.launch(
            "--database", "sandbox", ODOO_PYTHON=".venv/bin/python",
            ODOO_ENTRYPOINT="src/odoo/odoo-bin", ODOO_CONFIG="config with spaces.cfg",
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(json.loads(result.stdout), {
            "argv": ["-c", config.name, "--database", "sandbox"], "cwd": str(self.root),
        })

    def test_interpreter_filename_is_not_looked_up_in_path(self):
        (self.root / "local-python").symlink_to(sys.executable)
        result = self.launch(ODOO_PYTHON="local-python")
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_missing_configuration_has_a_diagnostic(self):
        result = self.launch(ODOO_CONFIG="missing.cfg")
        self.assertEqual(result.returncode, 1)
        self.assertIn("Configuration not found: missing.cfg", result.stderr)

    def test_python_file_must_be_executable(self):
        (self.root / "not-executable").touch(mode=0o644)
        result = self.launch(ODOO_PYTHON="not-executable")
        self.assertEqual(result.returncode, 1)
        self.assertIn("Python is not executable: not-executable", result.stderr)
