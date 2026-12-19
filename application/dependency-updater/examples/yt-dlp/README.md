# Example · yt-dlp and its JavaScript helper

Use this standalone version of the [Dependency Updater](../../) when you need YT-Duo’s size limit and solver checks.

Update yt-dlp and its pinned JavaScript helper together, then reopen your Python app once. The update lives in a user cache and leaves the original Python installation intact.

![Startup compares the active version with PyPI, verifies both wheels and tests the staged bundle before switching the cache and restarting.](assets/architecture.svg)

## Try it in a Python script

Use Python 3.10+ with a working yt-dlp installation. In a fresh virtual environment, run `python -m pip install "yt-dlp[default]"` for the baseline. Copy [downloader_updates.py](downloader_updates.py) beside `app.py`, then run `python app.py`.

```python
from downloader_updates import startup

if __name__ == "__main__":
    result = startup()
    print(result)
    from yt_dlp.version import __version__
    print("Active downloader", __version__)
```

Call once **before** importing yt-dlp, opening windows, acquiring a single-instance lock or starting jobs. Startup waits for the network. A current install prints `current`. An older one downloads up to 11,000,000 bytes automatically. After validation the script starts again with its original arguments and prints `restarted`. Windows waits for the child and returns its exit code. On Unix the new process replaces the original.

## Control the update

- Use `startup(auto_limit=0)` to check only. An update above the limit returns `available` with `latest` and `size`. After approval, call `install(result["latest"], result["size"], progress=print, checkpoint=lambda: None)` from the module and restart your app to activate it.
- For a GUI like YT-Duo, call `activate()` before importing the downloader, run `check()` in a worker and call `install()` while idle. The progress callback receives downloaded and total bytes. A checkpoint can raise to cancel before activation.
- If the network or verification fails, inspect `error` and `reason`. The previous selection stays in place until both wheels pass validation. A restart failure after the switch can be recovered by reopening the app.

## What gets installed

The updater accepts three-part numeric yt-dlp releases and an exact yt-dlp-ejs pin from PyPI. It checks the host, size and SHA-256 of each universal wheel, limits extraction and tests imports, solver files and downloader initialization in a separate interpreter. Only then does it replace `current.json` in `~/.cache/yt-dlp-updater`. The next launch prefers the selected bundle only if newer than the baseline.

This cache is shared by default. Change `cache()` to an app-specific path for separate environments. Keep it private and writable. Old bundles remain on disk for recovery. With the app stopped, move the pointer aside to return to the baseline. Only enable automatic updates if you trust the PyPI publishers. This adapter handles these two packages only. It does not resolve other dependencies, update external tools or support frozen executables.

Run `python -m unittest -v` here for the [offline checks](test_downloader_updates.py). YT-Duo [checks while idle](https://github.com/4Raisan/YT-Duo/blob/85269718d55221f9e361a338d4db6d3baba8b93a/native/src/updater.rs), [stages the two wheels](https://github.com/4Raisan/YT-Duo/blob/85269718d55221f9e361a338d4db6d3baba8b93a/src/ytduo/downloader_updates.py) and [activates them in a new worker](https://github.com/4Raisan/YT-Duo/blob/85269718d55221f9e361a338d4db6d3baba8b93a/src/ytduo/native_worker.py). The script restart is TangramStack’s adaptation.

Adapted from YT-Duo, copyright (c) 2026 Rashen Anupama (4Raisan). Keep the [MIT notice](../../../../LICENSE) when copying the code.
