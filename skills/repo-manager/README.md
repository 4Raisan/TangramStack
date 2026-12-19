# Repo Manager

Repo Manager is a Codex skill for maintaining GitHub projects. Use it to audit a README, draw an architecture diagram, prepare a desktop build or follow an issue through review.

**1.4.0-rc.3** · Complete extraction based on the Repo Manager 1.3.0 skill used for TangramStack's README · [MIT license](LICENSE)

## Try a read-only audit

1. Use a project with a README and a Codex installation that supports skills. Copy this whole `repo-manager` directory into the project's `.agents/skills/` directory. Check that `.agents/skills/repo-manager/SKILL.md` exists. For a ZIP, extract it into `.agents/skills/`. Keep one `repo-manager/` level. If you have a user-level copy, check which path Codex selects.
2. Open a fresh Codex session in that project. Select `$repo-manager` from the skills menu and enter this request.

   ```text
   $repo-manager Audit the local README against the files in this checkout.
   Report up to three issues with file references and suggested fixes.
   Keep the review read-only and offline.
   ```

3. Expect findings tied to local files or a report that no issues were found. Check that the audit left the worktree unchanged. A local review cannot establish the status of a published release or CI run.

## How it works

![A Codex request selects a guide, checks the project and reports evidence from a read-only audit or verified changes.](assets/architecture.svg)

[SKILL.md](SKILL.md) routes each task to a short guide. For example, [README review](references/readme-review.md) checks claims against the project, while [README visuals](references/readme-visuals.md#animated-banners) covers artwork and motion. [Contributions](references/contributions.md) and [releases](references/releases.md) separate local preparation from actions that need explicit authorization.

## Choose a task

| Goal | What to ask for |
| --- | --- |
| [Organize a repository](references/repository.md) | Propose a smaller root. Check About, the website URL, topics and licensing. |
| [Build a README](references/readme-review.md) | Verify screenshot, download links, workflow badges and architecture against the project. Review the result on desktop and mobile. |
| [Prepare a desktop build](references/releases.md#desktop-distribution) | Check Setup and Portable contents, repair behavior, startup and About versions, and the GitHub update path. Keep builds local. |
| [Fix an issue](references/small-fixes.md) | Reproduce it, add a regression test and prepare a local draft. For [Floci](references/profiles/floci.md), check the live upstream rules. |
| [Follow a PR](references/contributions.md#follow-an-issue-through-review) | Inspect current checks, reviews and comments. Report what still blocks readiness. |

A request to edit files leaves commits and pushes to separate explicit instructions. The bundled PR guide works independently of `github-pr-workflow`.

## Universal Trash

When a new build is ready, keep one local rollback version. For example, after verifying version 4, `Project X/Release/` contains version 4 and `Project X Trash/` beside the project contains version 3. Remove version 2 from trash only after both sets pass verification and permanent cleanup is authorized. A failed build leaves the previous versions in place.

The [rotation procedure](references/releases.md#universal-trash) covers downloads, their README and checksums. It leaves application data and GitHub Releases alone. Codex follows it during release work. There is no background deletion service.

## Try the banner

Open [tangram-preview.html](assets/tangram-preview.html) locally after extraction. Keep both SVGs beside it. The transparent banner displays at **506 × 184 CSS pixels** and scales down on narrow screens. The gap between the mark and title is about **24 px at rest** and **11 px at full tilt**.

| Element | Motion | Cycle |
| --- | --- | --- |
| Logo | The assembled mark tilts to reveal its layers | 6.4 s |
| Name | Light sweeps across the letters | 4.7 s |
| Tagline | Emphasis alternates between phrases | 5.8 s |

All three effects run together. Both lines stay readable throughout. With reduced motion enabled, the preview loads the [still](assets/tangram-static.svg). When adapting the [animated SVG](assets/tangram-assembly.svg), use the target project's artwork and approved wording. Update the still and alt text together.

## Limits

- Codex interprets the instructions. The skill has no background process or automatic synchronization with other copies.
- Local Git checks require Git. Live checks need network access and appropriate permissions. Publication requires explicit authorization.
- The preview tests browser playback. Verify GitHub's rendering separately after publication, especially theme switching and reduced motion.
