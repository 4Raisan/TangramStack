# Review a repository README

## Establish the baseline

Read the published README in its rendered context and the local source, including the end of the file. If one is unavailable, say which version you used. Identify the primary reader, what they can actually do today and one likely wrong assumption. Preserve working links, distinctive language, useful examples, credits and approved visuals. Check whether a generator owns the file.

Choose two or three concrete questions a new reader would ask. For example, “Can I use the updater today?”, “Which installer fits my machine?” or “Where do I submit a fix?” Answer using only what the page and its links expose, then compare with source, releases and project instructions. Record a short baseline before changing anything.

| Project | Useful first action and evidence |
| --- | --- |
| Collection or early project | Browse a linked index. Check entries against actual files and distinguish reserved, partial and usable work. Give a contribution path when there is nothing to run. |
| Desktop app | Choose the correct installer or portable build. Verify release assets, platform, architecture, first run, updates and support. |
| Website or web app | Try a verified live site or follow local setup. Check environment variable names and link to deployment details where relevant. |
| CLI | Install and run one working command. Show the expected result and point to flags and configuration. |
| Library or SDK | Import the public package and run a minimal example. Check version compatibility and [package contents](repository.md#check-a-library-from-source-to-package). |
| Research or mixed project | Find the paper or reproduce a result. Separate paths for distinct readers or distribution methods. |

For a new branded README or substantial redesign, apply the [animated banner workflow](readme-visuals.md#animated-banners). Inspect the current logo, exact project name, tagline and any approved motion before planning changes. For a review alone, assess the existing presentation within its intended scope.

## Show the product and the next step

For a new README or substantial refresh, lead with what works today. Keep the first useful action visible near the top. Apply the [visual guide](readme-visuals.md) and check [About, website and topics](repository.md#github-about-and-discovery) against the same evidence. Report metadata edits separately from README changes.

- **App or website.** Capture a current screenshot of the actual primary workflow with safe sample data. Use a readable crop, a local optimized image, descriptive alt text and a caption when the state needs context. Prefer PNG or WebP for screen pixels. Keep editable vector artwork in SVG. Check for account details, keys and personal data before including the image. If the app cannot run, use a verified current project image or report the missing capture.
- **Desktop downloads.** Link the release and the actual assets by OS and CPU, distinguish Setup from Portable and launchers, and give a short first-run instruction and checksum link when provided. Match every link to an asset in the intended tag. Pin a versioned filename to its matching tag. Use `latest/download` only for a stable filename. Label legacy platforms with their own release. For unreleased work, offer verified build steps and state availability.
- **Website.** Put the verified public or demo URL in the introduction and propose the same canonical URL in About. Check redirects, production versus preview, mobile layout and a representative action. Recheck old owner or repo slugs in links and badges after a rename.
- **Architecture.** Show the main path from a user action to the result with a short explanation and a [source-verified SVG](readme-visuals.md#architecture-svgs-and-performance-charts). Link deeper documentation where useful.

Compare [YT-Duo](https://github.com/4Raisan/YT-Duo#download) for screenshot and channel separation, [PyPack](https://github.com/4Raisan/PyPack#download) for artifact choices, [NetCroc](https://github.com/4Raisan/NetCroc#getting-started) for platform guidance and [Luxora](https://github.com/4Raisan/Luxora) for the live-site path.

## Review, revise, then judge again

Use the same questions and criteria before and after. For a review alone, report findings and stop before editing. For a rewrite, address the biggest obstacle first. Keep a targeted edit narrow even if the review finds other opportunities.

| Check | Evidence for a pass |
| --- | --- |
| Purpose and availability | The opening explains the benefit and current state. A reader can distinguish working features, previews and plans. |
| First action | Follow the main link or run the example from the stated starting point. It reaches the promised result with the documented prerequisites. |
| Accuracy | Check claims, counts, versions and examples against source or shipped artifacts. An empty directory, mockup or badge alone proves no capability. |
| Navigation and readability | Inspect the rendered page at desktop and phone widths. Essential text survives missing images. Links are descriptive, tables fit, and readers can reach details without searching a file tree. |
| Animated banner, when in scope | The centered transparent banner defaults to 506 × 184 px and scales down on phones. Check the visible logo-to-title gap at rest (about 24 px) and during the tilt (about 11 px). Verify concurrent, independent logo, title and tagline motion after a normal scroll. Size body images for their content. Confirm readable text in both themes and a transparent, motionless fallback. Record evidence from the actual embed or mark it unverified. |
| Maintenance | One place owns each detailed procedure. README summaries agree with component docs, contributor guidance, agent instructions and licensing where relevant. |

For each applicable check, record **pass**, **gap** or **unverified** with concrete evidence. Skip irrelevant checks. Avoid aggregate scores that conceal a broken first action. If a score is requested, explain its basis and keep unresolved blockers visible.

- Lead with the shortest honest route to a result. Include shell, working directory, configuration names, secret placeholders and expected output where needed. For a catalog, check each advertised entry against its destination. Label hypothetical examples clearly.
- Keep contributor details in the owning guide and operational agent instructions in their own file. For a docs-only PR, supply the reader problem, before/after behavior, link or render checks and outstanding gaps. Use the [target's contribution workflow](contributions.md) for publication.
- Check relative links from the file containing them against tracked paths with exact case, including nested documents, images and heading anchors. Follow external links that support key claims. Check [visuals](readme-visuals.md) when layout or artwork changes. A source scan cannot establish rendering or successful execution.
- Reopen the revised page as a new reader. Repeat the original questions, fix material regressions within scope and recheck affected paths. Stop when the reader can complete the verified action and remaining gaps are explicit. Report the most useful before/after evidence and any unverified claims.
- After authorized publication, compare the remote head and file with the intended revision. Wait for a distinctive changed phrase or link in the rendered README before judging it. If it still shows the old version after a fresh load, report that discrepancy separately. Follow the main link to the expected content, including the target heading. For release or workflow claims, follow the [repository checks](repository.md#follow-up-after-readme-and-portfolio-changes).
