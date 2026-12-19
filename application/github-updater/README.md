<h1><img src="assets/banner.svg" alt="GitHub Release Updater" width="100%"></h1>

Check for a newer build when your app starts. The user can keep working while your app checks GitHub and decide whether to download it.

![The app queries GitHub, offers a matching build and verifies the selected asset before returning its path.](assets/architecture.svg)

## Try a startup check

Copy [github_updater.py](github_updater.py) beside your entry script. Python 3.10+ is enough. Save this as `app.py` and run `python app.py` with internet access.

```python
from github_updater import Updater

app = Updater("4Raisan/YT-Duo", "4.8.0", "YT-Duo-{version}-Setup.exe")
result = app.check()
print(result)
if result["status"] == "available":
    if input(f"Download {result['latest']}? [y/N] ").lower() == "y":
        try:
            print("Verified file", app.stage(result["latest"]))
        except (OSError, ValueError) as error:
            print("Update skipped", error)
```

On the test run, `check()` offered 4.8.5. Press Enter to skip the download. For your app, replace the repository, running version and exact release filename. A fixed filename also works. In a GUI, run each network call on a background worker and show the prompt on the UI thread.

## How selection works

The updater reads the first 20 public releases and skips drafts, prereleases and tags outside `v1.2.3` or `1.2.3` format. It checks the filename and repository download URL, then picks the highest matching numeric version.

| Status | App behavior |
| --- | --- |
| `available` | Offer the newer build. |
| `current` | No matching build is newer. Continue startup. |
| `unpublished` | No compatible asset in the results. Check the naming pattern. |
| `offline` | The request or response failed. Retry later. |

## Download boundary

`stage()` checks the release again, requires a GitHub SHA-256 digest and a size up to 200 MiB, and restricts redirects to GitHub asset hosts. It removes partial downloads on failure. The caller owns the verified temporary file and its directory, including cleanup after use. Installation, platform signatures and relaunch belong to your app. A digest from the same service cannot establish publisher identity.

Run `python -m unittest -v` here for the [offline checks](test_github_updater.py). The extraction replaces YT-Duo’s edition rules with a filename pattern. See [startup](https://github.com/4Raisan/YT-Duo/blob/85269718d55221f9e361a338d4db6d3baba8b93a/native/src/updater.rs), [selection and staging](https://github.com/4Raisan/YT-Duo/blob/85269718d55221f9e361a338d4db6d3baba8b93a/src/ytduo/native_updates.py) and [redirect rules](https://github.com/4Raisan/YT-Duo/blob/85269718d55221f9e361a338d4db6d3baba8b93a/src/ytduo/updates.py).

Adapted from YT-Duo, copyright (c) 2026 Rashen Anupama (4Raisan). Keep the [MIT notice](../../LICENSE) when copying the code.
