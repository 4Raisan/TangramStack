import hashlib
import io
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from github_updater import Updater


def release(tag, **flags):
    name = f"Demo-{tag.removeprefix('v')}.zip"
    asset = {"name": name, "size": 3, "digest": "sha256:" + hashlib.sha256(b"zip").hexdigest(),
             "browser_download_url": f"https://github.com/demo/app/releases/download/{tag}/{name}"}
    return {"tag_name": tag, "assets": [asset], **flags}


class ReleaseTests(unittest.TestCase):
    def setUp(self):
        self.app = Updater("demo/app", "1.9.0", "Demo-{version}.zip")
        opener = patch("urllib.request.build_opener")
        self.open = opener.start().return_value.open
        self.addCleanup(opener.stop)

    def feed(self, *items):
        self.open.side_effect = [io.BytesIO(json.dumps(items).encode())]

    def test_highest_compatible(self):
        self.feed(release("2.0.0", draft=True), release("3.0.0", prerelease=True),
                  release("v1.10.0"), release("1.9.0"))
        self.assertEqual(self.app.check()["latest"], "1.10.0")

    def test_foreign_url(self):
        item = release("2.0.0")
        item["assets"][0]["browser_download_url"] = "https://example.org/other"
        self.feed(item)
        self.assertEqual(self.app.check()["status"], "unpublished")

    def test_no_downgrade(self):
        self.feed(release("1.8.0"))
        self.assertEqual(self.app.check()["status"], "current")

    def test_offline(self):
        self.open.side_effect = TimeoutError()
        self.assertEqual(self.app.check()["status"], "offline")

    def test_changed_release(self):
        self.feed(release("2.1.0"))
        with self.assertRaises(ValueError):
            self.app.stage("2.0.0")

    def test_verification_and_cleanup(self):
        with tempfile.TemporaryDirectory() as folder, patch.object(tempfile, "tempdir", folder):
            for data in (b"bad", b"long", b"zip"):
                self.open.side_effect = [io.BytesIO(json.dumps([release("2.0.0")]).encode()),
                                         io.BytesIO(data)]
                if data == b"zip":
                    self.assertEqual(Path(self.app.stage("2.0.0")).read_bytes(), data)
                else:
                    with self.assertRaises(ValueError):
                        self.app.stage("2.0.0")
                    self.assertEqual(list(Path(folder).iterdir()), [])
