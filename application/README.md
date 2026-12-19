# Application

## Complete

- [GitHub Release Updater](github-updater/) checks for a newer app build and stages a verified download.
- [yt-dlp Dependency Updater](yt-dlp-updater/) refreshes yt-dlp and its helper, then restarts your Python script.

Use either module independently. To follow YT-Duo’s order, check the app release first and run the dependency check when the result is `current` or `unpublished`. Run both before starting downloads.

## Not extracted yet

- [Download manager](download-manager/)
