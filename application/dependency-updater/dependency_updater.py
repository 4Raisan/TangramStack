"""Stage a project's Python dependencies and restart after a successful import test."""
import hashlib
from importlib import metadata
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import uuid


def _pip(*args):
    subprocess.run(
        [sys.executable, "-m", "pip", "--disable-pip-version-check", "--no-input",
         "install", "--quiet", "--only-binary=:all:", "--ignore-installed", *args],
        check=True, timeout=180, stdin=subprocess.DEVNULL,
    )


def _resolve(requirements, stage):
    from packaging.utils import canonicalize_name
    from packaging.version import Version

    report = stage / "plan.json"
    _pip("--dry-run", "--report", str(report), *requirements)
    plan = {}
    for entry in json.loads(report.read_text(encoding="utf-8"))["install"]:
        info = entry["metadata"]
        name = canonicalize_name(info["name"], validate=True)
        version = Version(info["version"])
        digest = entry["download_info"]["archive_info"]["hashes"]["sha256"]
        if not re.fullmatch("[a-f0-9]{64}", digest):
            raise ValueError(f"Missing wheel checksum for {name}")
        plan[name] = (version, digest)
    return plan


def _updates(packages, plan):
    from packaging.version import Version

    changes = {}
    for name in packages:
        latest = plan[name][0]
        try:
            current = Version(metadata.version(name))
        except metadata.PackageNotFoundError:
            current = None
        if current is not None and current > latest:
            raise ValueError(f"Refusing to downgrade {name} from {current} to {latest}")
        if current != latest:
            changes[name] = str(latest)
    return changes


def _stage(plan, modules, stage):
    lock = stage / "wheels.txt"
    lock.write_text("".join(f"{name}=={version} --hash=sha256:{digest}\n"
                            for name, (version, digest) in plan.items()), encoding="utf-8")
    bundle = stage / "bundle"
    _pip("--no-deps", "--require-hashes", "--target", str(bundle), "-r", str(lock))
    subprocess.run([sys.executable, "-I", str(Path(__file__).resolve()),
                    "--validate", str(bundle), *modules],
                   check=True, timeout=45, stdin=subprocess.DEVNULL)
    return bundle


def _validate(bundle, modules):
    from importlib import import_module

    sys.path.insert(0, str(bundle))
    for name in modules:
        module = import_module(name)
        paths = getattr(module, "__path__", None) or [module.__file__]
        if not any(path and Path(path).resolve().is_relative_to(bundle) for path in paths):
            raise ValueError(f"{name} did not load from the staged bundle")


def _activate(root):
    pointer = root / "current"
    if pointer.exists():
        selected = pointer.read_text(encoding="ascii")
        if re.fullmatch("[a-f0-9]{32}", selected) and (root / selected).is_dir():
            sys.path.insert(0, str(root / selected))
            return selected
    return None


def _restart(token):
    env = dict(os.environ, _TANGRAM_RESTART=token)
    command = [sys.executable, *sys.orig_argv[1:]]
    sys.stdout.flush()
    sys.stderr.flush()
    if os.name == "nt":
        raise SystemExit(subprocess.call(command, env=env))
    os.execve(sys.executable, command, env)


def startup(dependencies, *, cache, check_only=False):
    """Map pip requirements to import names. Call once before application imports."""
    from packaging.requirements import Requirement
    from packaging.utils import canonicalize_name

    if getattr(sys, "frozen", False) or not dependencies:
        raise ValueError("Use a Python script and at least one dependency")
    packages = []
    for spec, module in dependencies.items():
        req = Requirement(spec)
        if req.url or req.marker or not all(part.isidentifier() for part in module.split(".")):
            raise ValueError("Use index requirements and dotted module names")
        if module.split(".")[0] in sys.modules:
            raise RuntimeError(f"Call startup before importing {module}")
        packages.append(canonicalize_name(req.name))
    key = json.dumps([sys.executable, sys.implementation.cache_tag, dependencies], sort_keys=True)
    root = Path(cache).expanduser().resolve() / hashlib.sha256(key.encode()).hexdigest()[:16]
    try:
        selected = _activate(root)
        restarted = os.environ.pop("_TANGRAM_RESTART", None)
        if restarted:
            if restarted != selected:
                raise ValueError("The active bundle changed during restart")
            return {"status": "restarted"}
        root.mkdir(parents=True, exist_ok=True)
        with tempfile.TemporaryDirectory(dir=root) as tmp:
            stage = Path(tmp)
            plan = _resolve(list(dependencies), stage)
            changes = _updates(packages, plan)
            if not changes:
                return {"status": "current"}
            if check_only:
                return {"status": "available", "updates": changes}
            bundle = _stage(plan, dependencies.values(), stage)
            token = uuid.uuid4().hex
            bundle.rename(root / token)
            pointer = stage / "current"
            pointer.write_text(token, encoding="ascii")
            pointer.replace(root / "current")
        _restart(token)
    except (OSError, ValueError, KeyError, subprocess.SubprocessError) as error:
        return {"status": "error", "reason": str(error)}


if __name__ == "__main__" and sys.argv[1:2] == ["--validate"]:
    _validate(Path(sys.argv[2]), sys.argv[3:])
