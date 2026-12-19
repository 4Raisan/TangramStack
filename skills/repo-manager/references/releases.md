# Releases

## Establish the release target

1. Identify intended version, previous applicable release, channel, target repository, and exact source commit. Inspect tags and remote releases for collisions. Compare the right revision range, including squash merges and backports. Check version files, manifests, changelog, packaging scripts and tag conventions. Keep package, installer, updater and docs versions in agreement.
2. Use the existing release process. Check whether a release PR merge, branch push, tag, workflow dispatch, registry upload, or GitHub draft could trigger downstream changes. Confirm the user's authorization covers the specific action and destination. Resolve conflicting versions or duplicate tags before publishing.
3. Draft notes in user terms. Lead with breaking changes or required actions when present. Group meaningful additions, fixes and changes. State what breaks, who is affected, and the migration or workaround. Link to relevant docs and verified comparisons. Preserve approved security wording and keep unreleased work out of shipped notes.

## Local release files

For 4Raisan's projects, put final deliverables directly in one local `Release/` folder at the repository root. Use that exact spelling and capitalization. All platforms and variants share this folder. Do not nest platform, version, Setup or Portable directories. Keep intermediate files, logs, audits and signing material elsewhere.

```text
Release/
  AppName-1.2.3-Windows-x64-Setup.exe
  AppName-1.2.3-Windows-x64-Portable.zip
  AppName-1.2.3-macOS-arm64-Setup.pkg
  AppName-1.2.3-Linux-x64-Portable.AppImage
  README.md
  SHA256SUMS.txt
```

- Name each download `ProjectName-Version-Platform-Arch-Kind.ext`. Omit architecture when universal or unnecessary. Include only actual targets. Keep native extensions and any filenames required by package managers or updaters. A cross-platform skill needs only its versioned ZIP, such as `repo-manager-1.4.0.zip`, with the skill directory inside.
- Include one `README.md` covering the version, available filenames, platform choices, prerequisites and launch or installation steps. Checksums are optional unless the release process requires them. Use one SHA256 manifest with an entry per download or adjacent per-file checksum files if required.
- Add `/Release/` to the root `.gitignore`. Confirm `git check-ignore -v -- Release/README.md` matches and `git ls-files -- Release/` is empty. Check existing case variants and tracked files separately. Follow [Universal Trash](#universal-trash) before replacing a local version. Verify there are no subdirectories or unrelated files before delivery.
- Inspect build scripts, CI upload patterns, installer URLs, update manifests and README links before changing published names or paths. Keep older channels working. Verify the intended filenames against the built files, reject stale versions and unexpected extras, then generate checksums over the final bytes. Upload only approved files as GitHub Release assets after authorization. Keep the local directory out of commits and README download links.

## Universal Trash

Keep two local generations per project. Use the actual project root and its parent. For a project named `Project X`, the final layout after a successful upgrade is:

```text
Project X/Release/       current build (v4)
Project X Trash/         previous build (v3)
```

Both directories are flat. All supported platforms and variants move together with their matching README, optional checksums and other identified release sidecars. Keep the trash outside the project and out of Git. This policy covers generated local release files only. Never use it to purge source, user data, logs, unrelated files, other projects, tags or GitHub Releases.

1. **Inventory first.** Identify versions from the build configuration, release metadata and asset names. Compare using the project's version rules. Do not infer order from timestamps or alphabetical sorting. Record exact paths and hashes for each generation, including unversioned files. Resolve paths and check the expected parent. Reject symlinks, junctions, overlapping locations and ambiguous ownership. Stop on unrecognized contents or interrupted rotations and report what needs recovery.
2. **Stage the complete new build separately.** Verify all intended downloads, README, checksums and required tests before changing either retained set. A failed or incomplete build leaves both sets untouched. On the first build, create only `Release/`. A same-version rebuild must not evict the previous version. Handle downgrades or channel changes explicitly.
3. **Rotate with a rollback path.** For v4 replacing v3, temporarily park the existing v2 trash in a unique staging location beside the project. Move the complete v3 set to `Project X Trash/` and promote the staged v4 set to `Project X/Release/`. Use same-volume renames where possible. Never overwrite a collision. Verify both final inventories and hashes against the recorded sets. On failure restore the original locations when safe, preserve recovery copies and report partial moves. Do not prune anything on failure.
4. **Prune only after verification.** With explicit permission for permanent retention cleanup, permanently delete only the parked v2 files identified in step 1. Recheck each path and hash immediately before deletion. Remove only empty staging directories. Never recursively clear a project or trash folder. Without permission, keep the parked set and report its path and size. A request to commit or push alone does not authorize deletion.
5. **Check the result.** Confirm exactly one version in each occupied folder, check that neither set is tracked, and report current, retained and removed versions, locations and any exceptions. Repeating the operation on an already rotated build must leave the rollback copy intact.

For an existing mixed `Release/` with several versions, inventory each set first. Keep the newest verified version and its immediate predecessor. Apply the same checks and permission boundary to any older known files. Leave files whose version cannot be established untouched.

## Desktop distribution

| Variant | What to ship | Proof before claiming support |
| --- | --- | --- |
| Portable | Bundle the runtime, tools, libraries and data required for core use where redistribution permits. Document OS prerequisites, storage and optional network features. | Extract or run on a clean supported machine without developer tools. Test the main local action offline, from a path with spaces, without an installer or administrator rights. |
| Setup | Include essentials by default. Bundle other required dependencies when size and licensing allow. For a smaller setup, identify the exact prerequisites it must fetch, total download and offline limits. | Test first install, repeat install, repair, upgrade preserving settings, launch and uninstall. Record required prompts and privileges. |
| Launcher | State which runtime or downloads it needs before first use. | Verify the bootstrap on a clean machine. Reserve “self-contained” for an artifact that passes the offline check. |

**Repair.** Detect missing, incompatible or damaged dependencies before using them. Prefer verified bundled copies. Explain any required download or elevation and respect cancellation. Use the project's trusted sources, verify version, architecture and integrity before executing or replacing anything. Stage the replacement, preserve working binaries and user data, then recheck the dependency and main operation. Bound retries. On failure, roll back safely and offer actionable manual recovery. Test missing tools, damaged downloads, denied permissions, interrupted installs and a second run with nothing to repair.

**Version and updates.** Derive the application, package, installer, startup display, About dialog and CLI version where present from one version source. Show the *running* version immediately. Keep the latest available version and check status separate. Start the UI without waiting for the network. Honor update settings, provide a manual check in About and show a useful offline or retry state.

1. Query the intended GitHub owner, repository and channel. Validate the release and version using the project's version rules. Exclude drafts and exclude prereleases from stable. Match platform, architecture and installed variant explicitly. Offer the release page when no verified match exists.
2. Handle current, newer, locally ahead, unavailable, malformed, rate-limited and offline results. A failed check cannot prove the app is current. Confirm before installation or restart. Verify the selected asset and use the same recovery safeguards as repair.
3. Test from a previous version through restart. Confirm preserved settings, startup and About versions, and the next update check. Report source inspection, builds, clean-machine tests and live downloads separately for each platform.

Examples to inspect include [YT-Duo startup and updater](https://github.com/4Raisan/YT-Duo/blob/main/native/src/updater.rs), [NetCroc About](https://github.com/4Raisan/NetCroc/blob/main/src/netcroc/about.py), [OmniView update selection](https://github.com/4Raisan/OmniView/blob/main/app/electron/updates.cjs) and [Cosplay setup](https://github.com/4Raisan/Cosplay/blob/master/installers/unix/setup_template.sh). Recheck each implementation before carrying it over.

## Verify the distribution

- Record build and test commands and their results for the exact source commit. Distinguish CI coverage from an installed or end-to-end smoke test.
- For each distributed asset check name, version, architecture, package contents, companion files and install/run instructions. When a checksum manifest is stale or missing and the release process calls for one, regenerate it from the final staged assets and recompute each hash to verify the manifest before release. For externally supplied assets, compare against the intended trusted manifest. Verify signatures or provenance only when supplied or required. A matching checksum is evidence of byte integrity against a trusted value, not signing evidence.
- For desktop builds, smoke-test the actual installer or portable bundle on each claimed platform when feasible. Check first run and updater behavior when in scope. For websites, verify the targeted deploy or preview and migrations/rollback when relevant. For CLIs and libraries, verify the shipped binary or package through its public entry point.
- Record a reviewable release packet with tag, target SHA, version, notes, assets, checks and gaps. Prepare local drafts unless a remote draft is authorized. After authorized publication, recheck the release URL, tag target, downloadable assets, channel and related registry or updater only as applicable. Report mismatches before attempting repairs.

## Plan and verify hosted deployments

1. Identify the requested operation. A GitHub Release is a tagged distribution with notes and optional assets. A deployment runs a revision in a hosting environment. A package publication makes an installable version available in a registry. A single workflow may trigger several, so verify each outcome independently.
2. Use the existing workflow. Identify provider and project, preview/staging/production environment, source branch and commit, trigger, expected URL and required checks. Inspect workflow and provider settings for automatic effects of a push, merge, tag or workflow run. If you lack access, mark the trigger or destination unverified. Get explicit authorization for the deployment and any coupled publication before executing or triggering it.
3. Check deployment readiness for the exact revision. Include relevant build and test evidence, migration order and compatibility, and the rollback target or procedure when applicable. Flag irreversible migrations or unknown rollback behavior before acting.
4. After an authorized deployment, check provider status for the intended environment and revision. Visit the actual URL and run a representative smoke test within scope, such as opening a key route and checking expected content. Check redirects and audience access. Record deployment URL or run ID, intended and observed revision, and actual smoke-test result. Report a missing revision, inaccessible provider, or unrun smoke test separately. A successful job or HTTP response alone cannot establish that the intended revision is live and working. [GitHub deployment history](https://docs.github.com/en/actions/how-tos/deploy/configure-and-manage-deployments/view-deployment-history)

Tooling references: [GitHub release management](https://docs.github.com/en/repositories/releasing-projects-on-github/managing-releases-in-a-repository) · [Release Please](https://github.com/googleapis/release-please) · [Changesets](https://github.com/changesets/changesets) · [semantic-release](https://github.com/semantic-release/semantic-release) · [GoReleaser](https://github.com/goreleaser/goreleaser)

## Choose a version and handle a bad release

Read the project's versioning policy and compare the release diff with the
last stable tag. For projects that follow SemVer, use a patch for compatible
fixes, a minor for compatible features, and a major for breaking public API
changes. Follow the project's own conventions for 0.x versions and prereleases.

If a release is bad, record the broken version, affected platforms and
symptoms. Pause promotion and use the project's documented recovery mechanism.
If the bad release is already public, identify the last known good version
and issue a corrected release with a new tag. Verify assets, checksums and the
update channel before announcing recovery.
