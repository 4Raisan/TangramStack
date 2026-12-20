"""Check or refresh Repo Manager download panels and prepare a local ZIP."""
import argparse
import hashlib
from pathlib import Path
import re
import subprocess
import zipfile

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills/repo-manager"
START = "<!-- repo-manager:download -->"
END = "<!-- /repo-manager:download -->"


def version():
    metadata = (SKILL / "SKILL.md").read_text(encoding="utf-8").split("---", 2)[1]
    matches = re.findall(r'^\s*version:\s*["\']?(\d+\.\d+\.\d+(?:-(?:alpha|beta|rc)\.\d+)?)["\']?\s*$',
                         metadata, re.MULTILINE)
    if len(matches) != 1:
        raise SystemExit("Expected one skill version such as 1.4.0 or 1.4.0-rc.3")
    return matches[0]


def panel(prefix, number, url, filename):
    channel = "Release candidate" if "-rc." in number else "Prerelease" if "-" in number else "Stable"
    button = (f'<a href="{url}/{filename}"><img src="{prefix}assets/download.svg" '
              f'width="280" alt="Download Repo Manager {number} ZIP"></a>')
    if prefix:
        guide = prefix + "README.md"
        details = (f"**{number}** · {channel} · [Install Repo Manager]({guide}#install-in-your-project)"
                   f" · [Try an audit]({guide}#try-a-read-only-audit)")
    else:
        details = (f"**Version {number}** · {channel} · Windows, macOS and Linux · "
                   f"[SHA-256]({url}/SHA256SUMS.txt) · [MIT license](LICENSE)\n\n"
                   f"Choose **`{filename}`**. It contains the complete skill. "
                   "GitHub’s **Source code** archives contain all of TangramStack.")
    return f"{START}\n\n{button}\n\n{details}\n\n{END}"


def build(folder, filename):
    # Include tracked skill files and the two required download graphics.
    tracked = subprocess.check_output(
        ["git", "ls-files", "-z", "--", "skills/repo-manager"], cwd=ROOT
    ).decode().rstrip("\0").split("\0")
    files = {ROOT / name for name in tracked} | {SKILL / "assets" / name
                                                 for name in ("banner.svg", "download.svg")}
    folder.mkdir(parents=True, exist_ok=True)
    archive = folder / filename
    manifest = folder / "SHA256SUMS.txt"
    if archive.exists() or manifest.exists():
        raise SystemExit("Choose an empty staging directory to preserve earlier release files.")
    with zipfile.ZipFile(archive, "x", compression=zipfile.ZIP_DEFLATED) as bundle:
        for path in sorted(files):
            bundle.write(path, path.relative_to(SKILL.parent))
    with zipfile.ZipFile(archive) as bundle:
        for path in files:
            if bundle.read(path.relative_to(SKILL.parent).as_posix()) != path.read_bytes():
                raise SystemExit(f"ZIP mismatch: {path}")
    digest = hashlib.sha256(archive.read_bytes()).hexdigest()
    manifest.write_text(f"{digest}  {filename}\n", encoding="ascii", newline="\n")
    print(f"Verified {len(files)} files in {archive}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="Refresh the three download panels")
    parser.add_argument("--build", type=Path, metavar="DIR", help="Stage ZIP and checksum in DIR")
    args = parser.parse_args()
    number = version()
    filename = f"repo-manager-{number}.zip"
    tag = f"repo-manager-v{number}"
    url = f"https://github.com/4Raisan/TangramStack/releases/download/{tag}"
    changes = {}
    for folder, prefix in [(ROOT, "skills/repo-manager/"), (SKILL.parent, "repo-manager/"), (SKILL, "")]:
        path = folder / "README.md"
        text = path.read_text(encoding="utf-8")
        if text.count(START) != 1 or text.count(END) != 1 or text.index(START) >= text.index(END):
            raise SystemExit(f"Missing or invalid download markers in {path}")
        updated = text[:text.index(START)] + panel(prefix, number, url, filename) + text[text.index(END)+len(END):]
        if updated != text:
            changes[path] = updated
    if changes and not args.write:
        raise SystemExit("Stale download panels. Run with --write before packaging.")
    for path, text in changes.items():
        path.write_text(text, encoding="utf-8", newline="\n")
    print(f"Three download panels match {tag}")
    if args.build:
        build(args.build, filename)


if __name__ == "__main__":
    main()
