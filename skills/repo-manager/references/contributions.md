# Contributions, commits and pull requests

Adapted from the `github-pr-workflow` skill and companion guide. All steps can be applied from this package. Use [Small fixes and failed checks](small-fixes.md) to select an issue, validate a fix, or diagnose CI before publishing or updating the PR.

## Read the target's rules and establish the branch pair

- Identify whether the task is local preparation, draft publication, ready-for-review transition, update or monitoring. Read applicable workspace and repository instructions, CONTRIBUTING, current PR template, issue or assignment requirements, and relevant CI or hygiene workflows. Verify upstream and fork owner/name, fetch and push destinations, intended base and head refs, issue, and any existing PR for the same change.
- For an upstream contribution, compare the work to the intended upstream base (for example, upstream main to fork topic branch). Inspect both the commit range and the merge-base diff. Avoid including fork-only or unrelated commits. If the branch is wrong or dirty, preserve existing work and propose an isolated branch or checkout from the correct base. Recheck the actual head and base before publication. After transplanting or rebasing changes, rerun relevant tests on the resulting head before using them as validation evidence. Reuse an existing PR when it covers the same change.
- Tell the user which CLA, DCO, sign-off, signing, attribution/disclosure, assignment, or other gates apply. Cite the current rule and state what is outstanding. A cryptographic signature, DCO attestation, and CLA are distinct. Leave human consent or attestation to the user. Do not add their sign-off, sign an agreement for them, or claim a required signature is verified without evidence. If opening or reopening a PR would itself constitute agreement, obtain the user's explicit confirmation immediately before that action.

## Draft the pull request

- **Local draft.** Deliver the title and body using the target template, the exact upstream repository and base, the fork owner and head branch (and SHA if available), the related issue or existing PR, and any outstanding gates. Explain the trigger, resulting behavior, and how to verify it. For bug fixes, establish expected behavior, reproduce the failure where appropriate, and record the focused regression result. Mark checklist items only with evidence. Separate focused local tests, full local suite, and CI, and identify failures, skips and unrun checks. Use a closing issue link only when the change fully resolves it.
- **GitHub Draft PR.** Opening a draft creates a remote PR. Confirm authorization for that action, search for an existing PR for the same change, and reuse it where appropriate. Check the current CLA, DCO, signing, disclosure, and other requirements before acting. Determine whether opening a draft triggers a gate or constitutes consent. If it constitutes consent, obtain the user's explicit confirmation immediately before opening.
- **Ready for review.** Changing a draft to ready is a separate remote action. Verify the base, head, and current evidence, surface unresolved gates, and confirm authorization for the transition. A request to draft a PR locally authorizes preparation of text only.

## Follow an issue through review

Use the upstream's process. For 4Raisan's external fixes, default to a local draft, then a GitHub draft when publication is requested and the repository accepts drafts. Preserve an explicit request for a different state.

1. **Reproduce and draft.** Recheck open issues, claims and competing PRs. Reproduce on the intended base, add a focused regression test, verify the fix, and fill the template with actual results. After authorized publication, verify the PR URL, draft flag, branch pair, head SHA and required signatures.
2. **Check and respond.** On the current head, inspect required and optional checks, failed job logs, pending approvals, bot summaries, maintainer comments, submitted reviews and inline threads. Record each actionable item, evidence and resolution. Classify queued, skipped, cancelled, stale, failing and draft-only gates separately. Check whether a missing job runs only on ready or on maintainer approval. Avoid retrying a deterministic failure without a fix.
3. **Repeat on changes.** After each authorized push, obtain the new SHA, rerun applicable tests, refresh checks and reread new comments. If requested to monitor, follow the agreed stop condition and report remaining blockers. Do not repeatedly switch draft status to trigger checks. Return to draft, reply, resolve a thread or request another review only within explicit scope.
4. **Ready and beyond.** Verify current limits, conflicts, required checks available to drafts and unresolved feedback. Explain any gates that run only after readiness. Once authorized, mark ready, verify the new state and inspect newly triggered checks. Report approvals and outstanding work. Verify actual merge state separately. Merging, tagging and releasing each require their own scope. Upstream maintainers normally own their releases.

## Address review feedback

1. Read the PR conversation, submitted reviews, and inline threads. Confirm the latest head and whether each finding is still applicable. A general review request can require action even when GitHub shows zero unresolved threads. A clean bot review or a bot quota notice leaves human review requirements in place.
2. For a requested follow-up, check the current code, keep the change scoped, and rerun the smallest relevant test suite. Estimate edit, build, and remote CI time separately when asked. A focused selector may still compile the whole test module.
3. Once authorized, sign the follow-up commit when required, push it to the existing PR, and verify the new head and signature. If the user also authorizes a reply, post it in the matching inline thread when available or in the PR conversation for a general review. Name the change, commit, and actual verification result. Report the reply link and any pending CI or approval separately.

## Prepare and verify commits

Read recent subjects by this contributor in the target repository. For 4Raisan, prefer short, natural descriptions of one outcome, such as “Fix the startup update check” or “Tidy the download links”. Match local capitalization. A single line around 30–50 characters often works. Prefer clarity over a length target. Use a required format such as Floci's Conventional Commits when applicable. Avoid boilerplate, filler and generic summaries.

Group one coherent change with its tests and related docs. Split independent outcomes when the split leaves each commit usable. Commit at real completion points within the authorized scope. Keep Git's actual timestamps. Never synthesize intervals, backfill activity or rewrite history to make a contribution graph look natural. When only planning, give proposed groups without staging or committing.

1. Inspect `git status --short`, `git diff` (unstaged), and `git diff --cached` (staged). Check untracked paths and both halves of partially staged files. Keep unrelated changes, credentials and unintended generated output out of the commit. If unrelated work is already staged, preserve the index and isolate the contribution when needed.
2. Stage only intended paths or hunks. For a mixed file, use hunk staging such as `git add -p` and split hunks where useful. Review `git diff --cached` and `git diff --cached --check` before committing. Avoid `git add -A`, `git commit -a` and path arguments to `git commit` when a partial file must remain partial.
3. Write a short, action-oriented subject grounded in the staged diff, such as “Document portable installation” or, when required, “docs(readme): explain portable installation”. Add a body when it helps explain why. Follow the repository's message, signing and disclosure rules. After an authorized commit, inspect its exact paths, patch, message, SHA, and required signature. Check status again to confirm unrelated work is still present and report what was committed.

## Resolve conflicts and update branches

1. Start with `git status` and the unmerged path list (`git diff --name-only --diff-filter=U`). Identify whether a merge, rebase, or cherry-pick is active. Verify the target upstream/base and what is being applied before touching the index. Preserve unrelated staged, unstaged, and untracked work. If an existing operation's ownership, intent, or recovery state is unclear, stop and surface it. Use an isolated topic branch or worktree when starting fresh would avoid disturbing the original.
2. If no operation is active, choose the repository's accepted synchronization strategy. Rebase a private topic only with authorization to rewrite it. Prefer a permitted merge or a fresh topic from the intended upstream for shared branches. Use cherry-pick when transferring specific commits. Confirm authorization for the selected mutation and check publishing triggers.
3. Inspect the conflicting hunks, merge base where available, both sides, and the commits that introduced the changes. Preserve the intended behavior from each side as appropriate. During a rebase, Git's “ours” is the current rebased history and “theirs” is the commit being replayed. Identify sides by content and ref rather than applying a blanket choice. Follow repository instructions for generated outputs and lockfiles. Regenerate from the resolved sources using the prescribed tooling where required.
4. Stage resolved paths deliberately, including deletions. Check that no unmerged paths remain for this step, inspect the staged resolution and check for stray conflict markers (including `git diff --cached --check`). Run relevant checks when the intermediate state permits. Continue the active operation only once that step is resolved and authorized. Recheck each new conflict. Do not skip a commit without confirming its intended change is already present or explicitly out of scope.
5. Stop for a decision when intended behavior, dependency choices, or recovery consequences are uncertain. Abort only when authorized and after checking that the operation-specific abort will preserve work or that at-risk edits are backed up. Use the matching operation's abort command, not a hard reset. If recovery is uncertain, preserve state and report the blocker.
6. After completion, inspect status, the final commit range and the merge-base PR diff against the intended upstream base. Run relevant tests on the resulting head and verify both sides' required behavior. Keep force pushes and history rewrites subject to separate explicit authorization. If a force update is authorized, use an explicit lease against the reviewed remote SHA and stop if it has changed.

## Publish and verify only within scope

- Review the destination and requested action with the evidence packet before any write that lacks authorization. Permission to publish a PR does not include merge, force push, retargeting or history rewrite. After authorized publication or update, verify the PR link, base, head ref and current head SHA against the tested change. Verify required commit signatures.
- Attribute checks and review results to that SHA. After another push, mark older results stale until checks or reviews run again. Read actionable bot and human findings and report required maintainer or code owner approvals separately. When asked to monitor, follow through to the stated condition or a blocker that needs the user. Merge only with separate authorization and satisfied gates.

For work targeting Floci, read [Floci contribution rules](profiles/floci.md).

```sh
gh pr view 123 -R OWNER/REPO --json headRefOid,baseRefName,reviewDecision
gh pr checks 123 -R OWNER/REPO
```
