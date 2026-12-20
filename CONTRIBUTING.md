# Contributing to TangramStack

Start with something you already use in a working project. A reserved folder tells you where a component belongs. It can stay empty until there is a real implementation to share.

## Extract a component

1. **Identify the source.** Describe where the component runs and which problem it solves. Link to the original revision when it is public. Check that the code and assets can be shared and keep required attribution.
2. **Choose the smallest useful piece.** Find the closest area in the [component catalog](README.md#component-catalog). Document required dependencies, make project-specific settings configurable and leave credentials and private data out.
3. **Try it outside the original project.** Follow the integration steps from a clean directory or a second project. Record the prerequisites, the check you ran and the result you observed. If you could only verify it in the original project, say so.
4. **Update the catalog.** Keep the component README, its parent area's README and the root catalog consistent. Put diagrams beside the code they describe. Use [architecture/](architecture/) for notes that span multiple components.

## When is a component complete?

A complete component answers five questions. Link to the relevant files from its README so a reader can check each answer.

- [ ] **Implementation** — What code or configuration can I take into my project?
- [ ] **Architecture diagram** — Where does it run, what calls it and which external services does it depend on?
- [ ] **Explanation** — How does it work, and which design choices matter when adapting it?
- [ ] **Integration example** — What do I need to set up, what do I run and what result should I see?
- [ ] **Limitations** — Which environments, assumptions or failure cases should I account for?

Use **Not extracted yet** while the folder is reserved. Use **Partial** when real material is present but one or more items are missing. List those gaps in the component README. Use **Complete** only when all five are present.

## Update a Repo Manager download

Set the version once in [SKILL.md](skills/repo-manager/SKILL.md) when preparing a release. Use a version such as `1.4.0-rc.3` for a candidate or `1.4.0` for a stable release. From the repository root with Python 3.10+ and Git, run the following commands.

```sh
python tools/repo_manager_release.py --write
python tools/repo_manager_release.py --build ../repo-manager-staging
```

The first command refreshes the marked download sections on all three pages. The second refuses stale links, packages the tracked skill files and button graphics, verifies the ZIP and writes `SHA256SUMS.txt`. Use a fresh staging directory for each build. Run the script without arguments for a read-only consistency check.

Publication is separate. Use the printed tag for the release and attach the ZIP and checksum together. Verify both public links before announcing the release. Keep other TangramStack components independent of this version.

## Review and submit

For documentation changes, follow the affected links from the rendered README and check filenames, capitalization and status against the files on disk. For code changes, include the checks you ran and any steps you could not verify. Leave sample infrastructure and placeholder implementations out of the change.

Keep each commit focused on one concern. Use a short imperative subject such as `Document the component review process`. Maintainers work on `main` by default. If you contribute from a fork, target `main` and describe the source project, what you extracted and any remaining limits.

A public view of how components connect is planned. Leave its design for a separate request.

Contributions are licensed under the [MIT License](LICENSE).
