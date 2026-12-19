from importlib import metadata
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

from packaging.version import Version

import dependency_updater as updater


class DependencyTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)
        self.spec = {"demo-lib<3": "demo"}
        self.plan = {"demo-lib": (Version("2.0"), "a" * 64)}

    def test_preview_missing(self):
        with patch.object(updater, "_resolve", return_value=self.plan), patch.object(
            metadata, "version", side_effect=metadata.PackageNotFoundError
        ), patch.object(updater, "_stage") as stage:
            result = updater.startup(self.spec, cache=self.root, check_only=True)
            self.assertEqual(result, {"status": "available", "updates": {"demo-lib": "2.0"}})
            stage.assert_not_called()

    def test_current_and_downgrade(self):
        with patch.object(metadata, "version", side_effect=["2.0.0", "3.0"]):
            self.assertEqual(updater._updates(self.plan, self.plan), {})
            with self.assertRaisesRegex(ValueError, "downgrade"):
                updater._updates(self.plan, self.plan)

    def test_bad_hash(self):
        with patch.object(updater, "_pip"):
            (self.root / "plan.json").write_text(
                '{"install":[{"metadata":{"name":"demo","version":"1"},'
                '"download_info":{"archive_info":{"hashes":{"sha256":"bad"}}}}]}'
            )
            with self.assertRaisesRegex(ValueError, "checksum"):
                updater._resolve(["demo"], self.root)

    def test_real_import_probe(self):
        (self.root / "demo.py").write_text("ready = True")
        with patch.dict(sys.modules), patch.object(sys, "path", sys.path.copy()):
            updater._validate(self.root, ["demo"])
            with self.assertRaisesRegex(ValueError, "staged bundle"):
                updater._validate(self.root, ["unittest"])

    def test_failed_validation_preserves_selection(self):
        with patch.object(updater, "_resolve", return_value=self.plan), patch.object(
            metadata, "version", return_value="1.0"
        ), patch.object(updater, "_activate") as activate, patch.object(
            updater, "_stage", side_effect=subprocess.CalledProcessError(1, "probe")
        ), patch.object(updater, "_restart") as restart:
            def previous(root):
                root.mkdir()
                (root / "current").write_text("a" * 32)
            activate.side_effect = previous
            result = updater.startup(self.spec, cache=self.root)
            self.assertEqual(result["status"], "error")
            self.assertEqual(next(self.root.glob("*/current")).read_text(), "a" * 32)
            restart.assert_not_called()

    def test_restart_activates_bundle_without_second_check(self):
        def fake_stage(plan, modules, stage):
            bundle = stage / "bundle"
            bundle.mkdir()
            return bundle

        with patch.object(updater, "_resolve", return_value=self.plan) as resolve, patch.object(
            updater, "_stage", side_effect=fake_stage
        ), patch.object(metadata, "version", return_value="1"), patch.object(
            updater, "_restart", side_effect=SystemExit
        ) as restart, patch.object(sys, "path", sys.path.copy()):
            with self.assertRaises(SystemExit):
                updater.startup(self.spec, cache=self.root)
            token = restart.call_args.args[0]
            with patch.dict("os.environ", _TANGRAM_RESTART=token):
                self.assertEqual(updater.startup(self.spec, cache=self.root)["status"], "restarted")
            self.assertEqual(Path(sys.path[0]).name, token)
            resolve.assert_called_once()

    def test_reject_direct_url(self):
        with self.assertRaises(ValueError):
            updater.startup({"demo @ https://example.org/demo.whl": "demo"}, cache=self.root)
