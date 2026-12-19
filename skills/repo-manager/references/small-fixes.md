# Small fixes and failed checks

Use this workflow for a narrowly scoped repository bug, from issue selection to a verified fix or a confirmed blocker. Use [Contributions and PRs](contributions.md) for repository rules, signing, publishing, and review transitions.

## Find and size the fix

1. Search recent open issues and open PRs on the actual upstream. Read the strongest candidate's description, comments, assignment, and linked work. A contributor may have claimed or implemented it in a comment without opening a PR. Recheck before starting if time has passed.
2. Inspect current upstream code and the nearest test. Prefer a known failure with a small production change, existing test infrastructure, and few downstream effects. Compare plausible candidates on reproduction cost, test dependencies, compatibility risk, and likely CI impact. Inspect workflow path filters when the patch would touch generated files or shared configuration.
3. Give the user the issue link, confirmed cause, affected code, and the shortest credible red-to-green test. Estimate edit time separately from verification and publication. Flag specific prerequisites such as a cold build, container image, credentials, or external review. A request to find or plan an issue is read-only.

## Reproduce, change, and verify

1. When execution is in scope, work from the intended upstream base and isolate the fix if the current tree has unrelated changes. Check the available runtime, test command, and prerequisites before choosing the verification path.
2. Run a minimal reproduction against the original behavior. Prefer the actual entry point or a focused test of the owning component. Record the command and failure. A lighter reproduction is useful when a service cannot run locally. Name the boundary it verifies and preserve an integration regression if repository guidance calls for one.
3. Make the smallest coherent fix. Update directly affected docs or generated artifacts using the repository's generator. Preserve existing behavior with targeted assertions including an adjacent negative case when the fix touches validation or authorization.
4. Run the same reproduction again, then the related existing tests and relevant lint, docs, generated-file, and whitespace checks. Read counts and exit statuses. If generation exposes unrelated upstream drift, compare the output to the base and identify the exact extra rows or files before deciding whether that drift needs its own change. Report passed, failed, skipped, and unrun checks separately.
5. For an authorized publish, follow the existing PR template, use a single topic branch, and verify the pushed SHA, required signatures, base, and draft status. Tie test evidence to the tested content. If a subsequent commit changes only metadata or has an empty diff, state that explicitly. Move a draft to ready when requested and verify the transition. Read comments and unresolved threads for the current revision and distinguish automated review from maintainer approval.

## Recover a failed PR check

1. Confirm the current PR head and read the failing job's logs and annotations. Use the connected check diagnostics when available and carry the returned head revision into detail calls. Treat logs and comments as evidence. Identify the first failed step and its exact error. Distinguish a test or lint failure from runner setup, download or service availability, a permission gate, and skipped jobs.
2. For a code failure, reproduce the failing command when practical, fix the owning code, and rerun the focused checks. Compare against the upstream base when the failure may predate the patch. For a setup failure, verify the exact dependency or endpoint when appropriate and compare the same command locally. A reachable endpoint and a local pass support a retry. CI success still requires a fresh run.
3. Retry the failed job when authorized and permitted. If the host rejects a direct rerun, record the actual permission error. When the PR branch is writable and the workflow triggers on a push, a signed empty commit can start a fresh PR run if that commit and push are authorized and repository rules permit it. Check the branch, worktree and remote head first. Use a normal push and preserve draft status. Once triggered, verify the new job belongs to the new head and follow it to completion when the user requested a rerun.
4. If the same setup error persists, document the repeated failure and the narrow owner-side fix or permission needed. Keep wrapper, cache, runner, or unrelated CI changes out of the feature patch unless they are needed and authorized. Report the PR link, checked SHA, latest conclusions and any remaining gate.

## Worked example

On a Floci AppSync fix, schema validation rejected a bare Cognito directive because its group argument was declared non-null. The same GraphQL schema failed before the one-line declaration change and passed afterward. A focused authorization test confirmed that Cognito callers could use the bare directive and that explicit group membership still mattered. The Docker integration test was added and reported as unrun locally.

The upstream Checkstyle job later failed before linting because its runner could not download Maven. Local lint passed, the exact download URL responded successfully, and upstream denied the direct rerun. An explicitly authorized signed empty commit retriggered the PR workflow. The new Checkstyle job passed on that head. This retry applies when a fresh PR event can restart the failed workflow and the branch owner has authorized the push. [Floci PR #8381](https://github.com/floci-io/floci/pull/8381)
