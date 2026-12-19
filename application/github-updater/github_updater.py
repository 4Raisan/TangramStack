# Adapted from YT-Duo, Copyright (c) 2026 Rashen Anupama (4Raisan), MIT.
"""Discover and stage stable GitHub releases without running the asset."""
from dataclasses import dataclass
import urllib.parse
import hashlib
import json
from pathlib import Path
import re
import tempfile
import time
import urllib.request

MAX_ASSET_SIZE = 200 * 1024 * 1024


class AssetRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        parsed = urllib.parse.urlsplit(newurl)
        if parsed.scheme != "https" or parsed.hostname not in {
                "github.com", "release-assets.githubusercontent.com", "objects.githubusercontent.com"}:
            raise ValueError("Untrusted update redirect")
        return super().redirect_request(req, fp, code, msg, headers, newurl)


def version_parts(value):
    if not isinstance(value, str) or not re.fullmatch(r"v?\d+\.\d+\.\d+", value):
        return None
    return tuple(int(n) for n in value.lstrip("v").split("."))


@dataclass(frozen=True)
class Updater:
    repo: str
    current: str
    asset_pattern: str

    def __post_init__(self):
        if not re.fullmatch(r"[\w-]+/[\w.-]+", self.repo) or not version_parts(self.current):
            raise ValueError("Expected owner/repo and a three-part numeric version.")
        if not re.fullmatch(r"[A-Za-z0-9_-][A-Za-z0-9._-]*", self.asset_pattern.replace("{version}", "1")):
            raise ValueError("Use a plain asset filename with an optional {version}.")

    def _latest(self, client):
        request = urllib.request.Request(
            f"https://api.github.com/repos/{self.repo}/releases?per_page=20",
            headers={"User-Agent": "TangramStack", "Accept": "application/vnd.github+json"})
        with client.open(request, timeout=12) as response:
            releases = json.load(response)
        matches = []
        for release in releases:
            tag = release.get("tag_name")
            version = version_parts(tag)
            if not version or release.get("draft") or release.get("prerelease"):
                continue
            latest = tag.removeprefix("v")
            name = self.asset_pattern.replace("{version}", latest)
            url = f"https://github.com/{self.repo}/releases/download/{tag}/{name}"
            for asset in release.get("assets", []):
                if asset.get("name") == name and asset.get("browser_download_url") == url:
                    matches.append((version, latest, asset))
        return max(matches, key=lambda item: item[0], default=None)

    def check(self):
        try:
            match = self._latest(urllib.request.build_opener(AssetRedirect()))
            if match is None:
                return {"status": "unpublished"}
            version, latest, asset = match
            return {"status": "available" if version > version_parts(self.current) else "current",
                    "latest": latest, "url": asset["browser_download_url"], "size": asset.get("size")}
        except (OSError, ValueError, TypeError, KeyError, AttributeError):
            return {"status": "offline"}

    def stage(self, latest, *, progress=None, checkpoint=None):
        check = checkpoint or (lambda: None)
        check()
        client = urllib.request.build_opener(AssetRedirect())
        match = self._latest(client)
        if match is None or match[1] != latest or match[0] <= version_parts(self.current):
            raise ValueError("No matching upgrade. Check again.")
        _, _, asset = match
        expected = asset.get("digest") or ""
        size = asset.get("size")
        if not re.fullmatch(r"sha256:[a-f0-9]{64}", expected) or not isinstance(size, int) or not 0 < size <= MAX_ASSET_SIZE:
            raise ValueError("GitHub did not provide a valid asset checksum and size.")
        check()
        folder = Path(tempfile.mkdtemp(prefix="release-"))
        target = folder / asset["name"]
        try:
            hash_value = hashlib.sha256()
            received = 0
            request = urllib.request.Request(asset["browser_download_url"],
                                             headers={"User-Agent": "TangramStack"})
            if progress:
                progress(0, size)
            last_report = time.monotonic()
            with client.open(request, timeout=30) as response, target.open("wb") as output:
                read = getattr(response, "read1", response.read)
                while True:
                    check()
                    chunk = read(256 * 1024)
                    if not chunk:
                        break
                    received += len(chunk)
                    if received > size:
                        raise ValueError("The asset exceeded its published size.")
                    hash_value.update(chunk)
                    output.write(chunk)
                    now = time.monotonic()
                    if progress and (received == size or now - last_report >= 0.15):
                        progress(received, size)
                        last_report = now
            check()
            if received != size or "sha256:" + hash_value.hexdigest() != expected:
                raise ValueError("Asset verification failed. The existing app is intact.")
            return str(target)
        except Exception:
            target.unlink(missing_ok=True)
            folder.rmdir()
            raise
