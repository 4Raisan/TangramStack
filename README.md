<h1 align="center">
  <picture>
    <source media="(prefers-reduced-motion: no-preference)" srcset="assets/tangram-assembly.svg">
    <img src="assets/tangram-static.svg" width="506" alt="TangramStack — A small piece for complete systems.">
  </picture>
</h1>

TangramStack collects software and infrastructure from working projects so you can reuse one piece without adopting the whole system.

## Component catalog

**[Repo Manager](skills/repo-manager/)** is a Codex skill for reviewing repositories, building animated README banners, packaging apps and preparing pull requests and releases. [Try a read-only audit](skills/repo-manager/README.md#try-a-read-only-audit) or browse [Skills](skills/).

**[GitHub Release Updater](application/github-updater/)** checks for a matching app build at launch and verifies the download before handing it to your app.

**[yt-dlp Dependency Updater](application/yt-dlp-updater/)** updates the downloader and its JavaScript helper together, validates them and reopens your Python app once.

Eight more components are planned.

| Area | Not extracted yet |
| --- | --- |
| [Application](application/) | [Download manager](application/download-manager/) |
| [Backend](backend/) | [Authentication](backend/authentication/) · [Rate limiting](backend/rate-limiting/) |
| [Infrastructure](infrastructure/) | [Terraform](infrastructure/terraform/) · [Networking](infrastructure/networking/) |
| [Containers](containers/) | [Docker](containers/docker/) · [Compose](containers/compose/) |
| [Automation](automation/) | [CI/CD](automation/ci-cd/) |

Each component’s diagram belongs beside its implementation. [Architecture](architecture/) is reserved for notes and diagrams that span multiple components.

## What makes a piece reusable?

A **complete** extraction answers five questions. Here’s how they apply to the [GitHub Release Updater](application/github-updater/).

- **Implementation** — Which files do I need?
- **Architecture diagram** — Where does my app call the updater, and where does it contact GitHub?
- **Explanation** — How does it decide which release to offer?
- **Integration example** — How can I run a first update check and tell whether it worked?
- **Limitations** — What happens if the download stops halfway through?

A **partial** extraction lists the missing pieces in its README.

## Contribute a piece

Most pieces will come from Rashen’s own projects. If you have a working component to share, follow the [contribution guide](CONTRIBUTING.md) to isolate it, test it outside its original project and [check it for completeness](CONTRIBUTING.md#when-is-a-component-complete).

## Why TangramStack?

The [logo](logo.svg) fits seven tangram pieces into a square. Rearrange those same pieces and you can build a boat, a bird or a house. That’s the idea behind the collection.

A public view of how the software pieces fit together is planned.

[MIT License](LICENSE) · Copyright 2026 Rashen Anupama
