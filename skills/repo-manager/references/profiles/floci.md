# Floci contribution rules

Use this profile only for [floci-io/floci](https://github.com/floci-io/floci). Recheck the current upstream instructions, issue and bug-fix guidance, [PR template](https://github.com/floci-io/floci/blob/main/.github/pull_request_template.md), [hygiene workflow](https://github.com/floci-io/floci/blob/main/.github/workflows/pr-hygiene.yml) and active limits before acting. Apply the [draft and review loop](../contributions.md#follow-an-issue-through-review).

## Before opening or changing state

- Check assigned work and competing fixes. Count this author's open drafts and non-drafts. Compute the totals **after** the proposed action. The reviewed template allowed two open non-drafts and four open PRs overall for ordinary contributors. Recheck limits and exemptions every time.
- Document the incorrect behavior, expected AWS behavior and regression. For new actions, record SDK and CLI versions and wire-protocol evidence. Use the template's Summary, Type of change, AWS Compatibility and Checklist sections. Leave unverified boxes unchecked.
- Add or update integration coverage. Record focused results, `./mvnw test` and `./mvnw checkstyle:check` separately. Report environment failures, baseline failures and skipped cases. A focused pass cannot establish a full-suite pass.
- Verify the title and commit subjects against Conventional Commits, signatures on every non-merge commit and GitHub's verification status. Check current trailer and new-file punctuation rules, including restrictions on AI attribution trailers and em dashes. Surface conflicting disclosure obligations before publication.

## After publication

Check PR hygiene, contributor limits, CI summary and individual applicable shards, compatibility, native builds, documentation and partition checks. Identify jobs waiting for a maintainer. Read current Greptile, Qodo and Copilot findings when present, along with maintainer comments and code-owner requirements. Report the SHA reviewed and any remaining decisions. A bot score does not establish human approval.

[PR #11586](https://github.com/floci-io/floci/pull/11586) went through multiple rounds of drafts, feedback and new commits before merge. [PR #10810](https://github.com/floci-io/floci/pull/10810) illustrates a Lambda runtime change. [PR #7383](https://github.com/floci-io/floci/pull/7383) is an earlier example. Use these as history and check the current rules for every new PR.
