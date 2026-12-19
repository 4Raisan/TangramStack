# GitHub profile audit

1. Confirm the account and identify the profile repository. Read the live bio, public website, social links, pins, and profile README. Compare the pins to the README's featured projects. Use the profile page to distinguish actual pins from GitHub's Popular repositories section.
2. Inventory public repos and separate forks, archived projects, and original work. Check the metadata for every original repository. Open READMEs before proposing edits. Link upstream work to verified merged PRs.
3. Prioritize gaps in active and pinned projects. Distinguish an absent file, an unrecognized license, an unavailable feature, and a permission error. Check build, links, Pages and workflow references before proposing a rename or archive.
4. Record the audit date, account, public repo counts, observed evidence, next action, and any checks that need access. Verify renders separately from metadata.

Replace USER, OWNER and REPO with the actual names.

```sh
gh api users/USER
gh api graphql -f 'query={user(login:"USER"){pinnedItems(first:6){nodes{... on Repository{name}}} socialAccounts(first:10){nodes{provider url}}}}'
gh repo list USER --visibility public --limit 100 --json name,isFork,isArchived,description,homepageUrl,defaultBranchRef,repositoryTopics
gh api repos/OWNER/REPO/community/profile
gh api repos/OWNER/REPO/readme --jq '{path,size,html_url}'
gh api repos/OWNER/REPO/license --jq '{path,spdx:.license.spdx_id}'
gh release list -R OWNER/REPO
gh search prs --author USER --merged --limit 100 --json repository,url,title
```

If the list reaches the limit, paginate before claiming completeness. Count upstream PRs by canonical repository and exclude PRs in the account's own repositories.

| Repo | Original/fork | Pinned | README | License | Topics | Website | Default branch | Community files | Action and evidence |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| OWNER/REPO | | | | | | | | | |
