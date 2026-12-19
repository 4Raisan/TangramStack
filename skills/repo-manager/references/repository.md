# Repository and README

## Audit and organize

For 4Raisan's repositories, keep the root small and names plain. Retain required entry points, manifests, build configuration, license and project instructions. Group related material under familiar paths such as `src/`, `tests/`, `docs/assets/` and `scripts/` where the stack supports them. Use a single asset directory and avoid empty folders or one-file wrappers. Keep [local release files](releases.md#local-release-files) ignored. Compare the root file list before and after, check moved references with a case-sensitive search, and rerun the affected build, tests and links. Preserve user work and existing public paths.

Map source, build outputs, examples, documentation, community files and generated files before changing layout. Inspect consumers such as package exports, imports, CI, deployment config and relative links before moving paths. Respect the stack's normal layout. For a small project, a README and existing project files may be sufficient. Give a larger project a docs entry point and clear ownership of detailed guides. Avoid duplicating instructions across files. Update the source of generated docs.

For README content and verification, use the [README review](readme-review.md). For library imports and package claims, also check the built artifact below.

### Check a library from source to package

For a library with multiple entry points, compare the source entry point, package export map, build outputs, type declarations and shipped files. Check that each documented import or CDN path resolves from the built or packed artifact. Prefer small runnable examples grouped by capability, with browser and Node checks where both are supported. Compare the published tag, package version and release notes, and link feature changes to their docs. Cross-check contributor instructions against current scripts, test paths and the intended PR base. Report mismatches and distinguish manifest inspection from execution.

Anime.js is a case study in a modular source tree with explicit package exports, runnable capability demos, browser and Node test entry points, and feature notes that link to documentation. Its contributing guide points PRs at its development branch. Use the target project's own branch and commands. [Source entry point](https://github.com/juliangarnier/anime/blob/master/src/index.js) · [Package manifest](https://github.com/juliangarnier/anime/blob/master/package.json) · [Examples](https://github.com/juliangarnier/anime/tree/master/examples) · [Contribution guide](https://github.com/juliangarnier/anime/blob/master/CONTRIBUTING.md) · [Releases](https://github.com/juliangarnier/anime/releases)

## GitHub About and discovery

1. Confirm the exact GitHub host and owner/repository, including whether the target is a fork. Read the current description, website, topics and Releases, Deployments and Packages display settings where accessible. Mark inaccessible fields unknown rather than guessing from a missing section. Check source, manifests, release assets, deployment records and registry listings for the claims that matter. Treat screenshots as examples or historical evidence.
2. Write a short description that leads with what people can do. Say demo or MVP when that changes expectations. Name a technology only if it helps explain the project or find it. Choose one canonical Website link for the reader's main action, such as a live app, product site, docs or a stable demo. Check the final destination after redirects, audience access and intended environment. Leave the field blank if no suitable URL can be verified. Label demos and previews wherever they are linked.
3. Propose topics by purpose, project type and verified technology. Prefer a few specific search terms over synonyms and dependency inventories. Show the current set, each keep/add/remove decision with a reason, and the complete proposed set. Follow GitHub's topic rules (lowercase letters, digits and hyphens, up to 50 characters per topic and 20 topics per repository). GitHub says topic names are public even when created in a private repository. Avoid sensitive terms. [GitHub topic rules](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/classifying-your-repository-with-topics)
4. Propose each homepage display choice separately.

| Section | Show when |
| --- | --- |
| Releases | Verified GitHub releases offer useful downloads or version history to the intended audience. |
| Deployments | The repository has useful deployment records visible to the intended audience. A working external URL alone does not establish that GitHub has deployment records. |
| Packages | A useful, accessible package is associated with the repository's GitHub Packages section. For external-only registries, link the verified package in the README. |

Recommend hiding sections without useful content when absence is verified. Leave uncertain settings as pending review. These choices control homepage presentation. Release creation, deployment, and package publication are separate operations.

5. Align About and README naming, description and link destinations. Use specific labels such as Live demo, Production, Preview, Docs, Downloads, or Package. Check badge destinations as well as their claims. Present a before-and-after table for description, Website, topics and each checkbox, including exact values, verification and outstanding decisions.
6. Get explicit authorization before saving remote settings. Verify the target, permissions and supported fields for the tool in use. GitHub documents description and homepage updates separately from the topics operation, which replaces the entire set. Reread topics before an authorized replacement and stop if they changed since review. For unsupported or unreadable fields, give the manual path: repository homepage → About gear → Edit repository details → review the fields and Include in the home page controls when shown. After an authorized save, reread the affected fields. [GitHub repository API](https://docs.github.com/en/rest/repos/repos#update-a-repository) · [Replace all topics](https://docs.github.com/en/rest/repos/repos#replace-all-repository-topics)

## Community files and licensing

For a new owner-controlled project, suggest MIT when the owner wants a permissive license and the project can use it. With explicit approval, use the standard full text in root `LICENSE`, confirmed copyright year and holder, then align README, package metadata, distribution notices and GitHub detection. Preserve an existing license and identify any third-party terms separately. Never infer MIT from another project in the same account.

- Make CONTRIBUTING describe the real setup, tests, issue workflow and expectations. Use issue and PR templates where they improve triage or review. Verify the real contact, owner, and procedure before documenting support, security reporting, or a code of conduct.
- Read LICENSE, NOTICE, asset credits and third-party notices. Keep existing legal text and attribution intact. Check whether dependencies, fonts, screenshots, logos and vendored code have separate terms. Match README and package claims to the evidence.
- If license intent, ownership or reuse rights are unclear, identify the gap and ask the owner for the decision. Avoid selecting a license, replacing legal text, or asserting rights without authorization and evidence.

Sources: [GitHub repository guidance](https://docs.github.com/en/repositories/creating-and-managing-repositories/best-practices-for-repositories) · [Auth0 community file examples](https://github.com/auth0/open-source-template) · [Flask quick start](https://github.com/pallets/flask)

## Follow-up after README and portfolio changes

Check the default-branch head and inspect its Actions runs by SHA. When path filters omit a docs-only commit, record the latest relevant run and its SHA separately. Open job details for failed, skipped and cancelled checks. Retry transient failures when authorized and verify the result. Compare the README's version, filenames and platform claims with the latest published release and actual assets. Check links and demos again after publication.

## First CI workflow and Pages demo

Start from the same commands contributors run locally. Add a read-only workflow
for pushes and pull requests, set up the runtime declared by the project, and
use the lockfile when installing dependencies. Run lint, tests and a build where
the project provides them. Confirm a real workflow run on the intended branch.

For a static browser demo, build or copy only the public site into a staging
directory with an index.html at its root. Configure Pages for GitHub Actions.
Upload the staging directory as the Pages artifact and deploy it in the
github-pages environment with pages: write and id-token: write permissions.
Restrict deployment to the default branch and allow a manual rerun. Verify
the public URL and at least one normal user flow before linking it in About.

```sh
gh workflow list -R OWNER/REPO
gh run list -R OWNER/REPO --workflow pages.yml
gh api repos/OWNER/REPO/pages --jq '{url:.html_url,build_type}'
```

[GitHub Pages custom workflows](https://docs.github.com/en/pages/getting-started-with-github-pages/using-custom-workflows-with-github-pages)
