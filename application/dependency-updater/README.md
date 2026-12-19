<h1><img src="assets/banner.svg" alt="Dependency Updater" width="100%"></h1>

Choose the Python packages your app manages. At startup, the updater checks their versions, installs missing or newer packages in a private directory and tests imports before reopening your script. The original environment stays intact.

![The app resolves compatible wheels with pip, verifies their hashes, tests imports in a fresh process and switches the cache before restarting.](assets/architecture.svg)

## Try it with two packages

Use Python 3.10+, pip 22.2+ and `packaging`. In a fresh virtual environment, run `python -m pip install packaging idna==3.6`. Copy [dependency_updater.py](dependency_updater.py) beside this `app.py` and run `python app.py`.

```python
from pathlib import Path
from dependency_updater import startup

if __name__ == "__main__":
    result = startup(
        {"idna<4": "idna", "PyYAML": "yaml"},
        cache=Path.home() / ".cache" / "my-app",
    )
    print(result)
    if result["status"] != "error":
        import idna
        import yaml
        print(idna.__version__, yaml.__version__)
```

Each key is a pip requirement and each value is the module to test. For example, PyYAML imports as `yaml`. Replace the mapping and cache location for your project. Call once before importing managed packages, opening a window or taking a process lock.

## What happens on launch

- **Preview** with `check_only=True`. The result is `available` with an `updates` mapping when a direct dependency is missing or outdated. Resolution can still download metadata or wheels.
- **Update** by omitting that flag. pip resolves the whole set against your configured index. The updater pins the resolved wheels by version and SHA-256, stages them together, then imports each requested module in a separate Python process and checks its location.
- **Restart** after a successful test. The updater switches the `current` file atomically and starts the same script with its arguments. Windows waits for the child process. Unix replaces the running process. The new launch returns `restarted` and skips the network check. Later launches return `current` until a direct dependency changes.
- **Recover** from `error` by inspecting `reason` and pip output. A failed install or import leaves the previous selection in place. If relaunch fails after switching, reopen the app. To return to the baseline, stop the app and move the cache’s `current` file aside.

## Boundaries

Use a private, writable cache and trusted packages. Validation executes package code. Hashes check the selected downloads against pip’s plan. An import test cannot prove application compatibility. Cap versions where needed.

This adapter supports importable Python wheels, including platform wheels and extras. It skips source builds and rejects direct URLs, environment markers and downgrades of requested packages. List transitive dependencies explicitly if their changes should trigger an update. The cache is scoped to the interpreter and configuration. Old bundles remain on disk. Use a single updater at a time. Startup blocks during pip calls. Frozen executables, system packages and other language runtimes need their own installer.

## Source and tests

The [yt-dlp example](examples/yt-dlp/) preserves YT-Duo’s original two-wheel flow, download limit and solver checks. This reusable version keeps its staged validation and cache switch, using pip for package selection and installation. Run `python -m unittest -v` here for the [offline tests](test_dependency_updater.py).

Adapted from [YT-Duo](https://github.com/4Raisan/YT-Duo/blob/85269718d55221f9e361a338d4db6d3baba8b93a/src/ytduo/downloader_updates.py), copyright (c) 2026 Rashen Anupama (4Raisan). Keep the [MIT notice](../../LICENSE) when copying the code.
