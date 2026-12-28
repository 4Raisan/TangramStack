<h1 align="center">
  <picture>
    <source media="(prefers-reduced-motion: no-preference)" srcset="assets/tangram-assembly.svg">
    <img src="assets/tangram-static.svg" width="100%" alt="TangramStack — A small piece for complete systems.">
  </picture>
</h1>

TangramStack collects software and infrastructure from working projects so you can reuse one piece without adopting the whole system.

## Component catalog

### [Repo Manager](skills/repo-manager/)

Review repositories, design README banners and prepare releases with this Codex skill.

<!-- repo-manager:download -->

<a href="https://github.com/4Raisan/TangramStack/releases/download/repo-manager-v1.4.0-rc.3/repo-manager-1.4.0-rc.3.zip"><img src="skills/repo-manager/assets/download.svg" width="280" alt="Download Repo Manager 1.4.0-rc.3 ZIP"></a>

**1.4.0-rc.3** · Release candidate · [Install Repo Manager](skills/repo-manager/README.md#install-in-your-project) · [Try an audit](skills/repo-manager/README.md#try-a-read-only-audit)

<!-- /repo-manager:download -->

### [Repository graphs](skills/README.md#repository-graphs)

Use **[Graphify Repo](skills/graphify-repo/)** to trace a dependency and check the source lines. Use **[CodeWeb](skills/codeweb/)** to explore a project in the browser or [convert a graph in either direction](skills/codeweb/README.md#exchange-graphs).

### [Application](application/)

**[GitHub Release Updater](application/github-updater/)** checks for a matching app build at launch and verifies the download before handing it to your app.

**[Dependency Updater](application/dependency-updater/)** checks Python packages you choose, tests updates in a separate process and reopens your app once.

### Reusable components by area

**[Application](application/)** · [JSON and Form Client](application/api-client/) · [Meeting Window Filter](application/meeting-window/) · [Window Capture Fallback](application/window-capture/) · [DPI-Aware Window Sizing](application/dpi-sizing/) · [Bounded Activity Log](application/activity-log/) · [Window Controls](application/window-controls/) · [GitHub Footer Links](application/github-footer/) · [Keep Windows On Screen](application/window-position/) · [Windows Filename Cleaner](application/windows-filename/) · [Collision-Free Output](application/unique-output/) · [Transfer Progress](application/transfer-progress/) · [Latest Request Wins](application/latest-request/) · [Electron Sender Gate](application/electron-sender/) · [Layout Collision Audit](application/layout-audit/) · [Client Route Matcher](application/route-matcher/) · [Small-Screen Recovery](application/workspace-recovery/) · [Counter Reset Detector](application/counter-rates/) · [CSV Formula Guard](application/csv-cell/) · [OCR Image Sizing](application/ocr-sizing/) · [HTTP Byte-Range Reader](application/byte-range/) · [Fuzzy Name Search](application/fuzzy-search/) · [Uniform Frame Detector](application/uniform-frame/) · [Repository Card Formatter](application/repository-card/) · [Parent Monitor Centering](application/dialog-centering/) · [Task Announcement Queue](application/task-announcements/) · [Per-App Usage Grouping](application/usage-grouping/) · [API Base Resolver](application/api-base/) · [Request Timeout Guard](application/request-timeout/) · [Revoked Session Cleanup](application/session-cleanup/) · [Event Stream Subscription](application/event-stream/) · [URL Slug Builder](application/url-slug/) · [Validated JSON Request](application/json-request/) · [Structured Data Encoder](application/structured-data/) · [Visible Window Filter](application/visible-windows/) · [Display Picker](application/display-picker/) · [Frame Read Timeout](application/frame-timeout/) · [Client Area Crop](application/client-crop/) · [Thumbnail Refresh](application/thumbnail-refresh/) · [OCR Retry Crop](application/ocr-retry-crop/) · [Single Instance Signal](application/instance-signal/) · [Windows Title Bar Palette](application/window-palette/) · [Copy Confirmation](application/copy-feedback/) · [Popup Shade](application/popup-shade/) · [Scroll Selection Into View](application/scroll-selection/) · [Popup Wheel Forwarding](application/popup-wheel/) · [Status Pill](application/status-pill/) · [Draggable Title Label](application/title-drag/) · [Content-Driven Window Height](application/content-height/) · [Monitor Work Area](application/monitor-work-area/) · [Logical Monitor Height](application/logical-height/) · [Caption Hit Testing](application/caption-hit-test/) · [Linked Time Fields](application/linked-times/) · [Merged Media Verifier](application/media-verifier/) · [Download History Lookup](application/download-history/) · [Orphan File Sweep](application/orphan-sweep/) · [Quality Choice Builder](application/quality-choices/) · [Settings Location Migration](application/settings-migration/) · [Direct Upload Client](application/direct-upload/) · [Banner Cropper](application/banner-crop/) · [Utility Class Merger](application/utility-classes/) · [Desktop Preload Bridge](application/desktop-preload/) · [Desktop Support Links](application/desktop-support-links/) · [Recent File Persistence](application/recent-file-persistence/) · [File-Specific Draft Key](application/draft-filename/) · [Draft Directory Pruning](application/draft-retention/) · [Text Encoding Probe](application/text-encoding-probe/) · [Document Type Probe](application/document-type-probe/) · [Document HTML Sanitizer](application/document-html-sanitizer/) · [Current PDF Page Tracker](application/current-pdf-page/) · [Visible Page Render Queue](application/visible-page-render-queue/) · [ZIP Entry Expansion Limit](application/zip-entry-limit/) · [Recent Document Menu](application/recent-document-menu/) · [Child Process Cancellation](application/process-cancellation/) · [Compact Package Index](application/package-index/) · [Streaming Package Index](application/streaming-index/) · [Batch Version Lookup](application/batch-versions/) · [Windows DPI Initialization](application/dpi-initialization/) · [Tk Worker Event Pump](application/tk-event-pump/) · [Virtual Environment Creator](application/virtual-environment/) · [Atomic JSON Settings](application/atomic-settings/) · [Corrupt Settings Backup](application/corrupt-settings/) · [Transport Heartbeat](application/transport-heartbeat/) · [Windows Argument Quoting](application/windows-arguments/) · [Windows Environment Block](application/windows-environment/) · [Capture Retention Ledger](application/capture-retention/) · [Recoverable Workspace Trash](application/workspace-trash/) · [Spoken Task Controls](application/spoken-controls/) · [Decision Audit Record](application/decision-record/) · [Saved Layout Validator](application/saved-layout/) · [Panel Docking](application/panel-docking/) · [Split-Pane Geometry](application/pane-geometry/) · [Measured Text Wrapping](application/measured-wrap/) · [Narration Partitioner](application/narration-parts/) · [Typed Tauri Command Bridge](application/tauri-command/) · [Local Media URL Adapter](application/local-media-url/) · [Scene Coverage Validator](application/scene-coverage/) · [Bundled Tool Locator](application/bundled-tool/) · [Source Path Exclusions](application/source-path-exclusions/) · [Source Offset Locator](application/source-offset-locator/) · [Relative Import Resolver](application/relative-import-resolver/) · [Python Import Resolver](application/python-import-resolver/) · [HTTP Route Extractor](application/http-route-extractor/) · [Frontend Call Finder](application/frontend-call-finder/) · [Dropped Directory Reader](application/dropped-directory-reader/) · [Parser Worker Cancellation](application/parser-worker-cancellation/) · [Graph Lookup Indexes](application/graph-lookup-indexes/) · [Node Collision Resolver](application/node-collision-resolver/) · [Graph Fingerprint](application/graph-fingerprint/) · [Floating Panel Placement](application/floating-panel-placement/) · [Screen Edge Trigger](application/screen-edge-trigger/) · [Maximize and Restore Toggle](application/maximize-restore/) · [Tk Title Bar Controls](application/tk-title-controls/) · [Close to Tray Preference](application/close-to-tray/) · [Conditional Update Button](application/conditional-update-button/) · [Tk GitHub Sidebar Button](application/github-sidebar-button/) · [Plain-Language Error Summary](application/error-summary/) · [Resolver Comparison](application/resolver-comparison/) · [Baseline Health Check](application/baseline-health-check/) · [Data Precision Notice](application/precision-notice/) · [Usage CSV Export](application/usage-csv/) · [Calendar Label Spacing](application/calendar-labels/) · [Daily Series Validator](application/daily-series/) · [Durable Single-File Write](application/durable-write/) · [SVG Grid Consistency Check](application/svg-grid/)

**[Backend](backend/)** · [Live Session Verifier](backend/authentication/) · [Shared Request Limiter](backend/rate-limiting/) · [Payment Status Recheck](backend/payment-recheck/) · [Upload Type Check](backend/upload-type/) · [Expired Content Archiver](backend/expired-content/) · [Stored Upload Verifier](backend/stored-upload/) · [GitHub Ownership Check](backend/github-ownership/) · [Bounded API Cache](backend/bounded-cache/) · [Message Size Guard](backend/frame-limit/) · [Authenticated Create Endpoint](backend/create-endpoint/) · [Task Edit Policy](backend/task-edit-policy/) · [Role Gate](backend/role-gate/) · [One-Use Email Confirmation](backend/email-confirmation/) · [Verification Link Issuer](backend/verification-link/) · [Rate Limit Keys](backend/rate-limit-keys/) · [Signed Payment Callback](backend/signed-callback/) · [Duplicate Settlement Guard](backend/settlement-guard/) · [Order Total Matcher](backend/order-total/) · [Webhook Log Redactor](backend/webhook-redaction/) · [Object Storage Adapter](backend/object-storage/) · [Account Number Mask](backend/account-mask/) · [Route Group Switch](backend/route-groups/) · [Bounded Page Parser](backend/pagination/) · [Targeted Event Delivery](backend/event-delivery/) · [Live Session Revalidation](backend/session-revalidation/) · [Schedule Overlap Check](backend/schedule-overlap/) · [Minimum Notice Rule](backend/minimum-notice/) · [Subscription Allowance](backend/allowance-snapshot/) · [Throttled Expiry Sweep](backend/expiry-sweep/) · [Currency Quote Cache](backend/quote-cache/) · [Transactional Cleanup Queue](backend/transactional-cleanup/) · [Shared Media Deletion Guard](backend/media-claim/) · [Retryable Object Cleanup](backend/object-cleanup/) · [Same-Origin Write Check](backend/same-origin/) · [Signed Browser Session](backend/signed-session/) · [Login Attempt Reservation](backend/login-reservation/) · [Deduplicated Visit Signal](backend/visit-signal/) · [Streaming Body Limit](backend/body-limit/) · [Dated Sitemap Generator](backend/sitemap/) · [Upload Retry Matcher](backend/upload-retry/) · [Short Public ID Allocator](backend/public-id/) · [Storage Backend Selector](backend/storage-selector/) · [Expiring Record Reader](backend/active-records/) · [Orphan Cleanup Dispatcher](backend/orphan-dispatch/) · [Public Storage Errors](backend/storage-errors/) · [Non-Cacheable JSON Response](backend/no-store-json/) · [Project Membership Check](backend/project-access/) · [Duplicate-Safe Task Joining](backend/task-membership/) · [Booking Retry Lookup](backend/booking-retry/) · [Availability Window Check](backend/availability-window/) · [Atomic Result Recording](backend/atomic-booking/) · [Slot Conflict Translator](backend/slot-conflict/) · [Basis Point Fee Calculator](backend/basis-point-fee/) · [Per-Task Model Override](backend/model-override/) · [Provider Attempt List](backend/provider-attempts/) · [Provider Base URL](backend/provider-base-url/) · [Model Discovery Adapter](backend/model-discovery/) · [Recent Activity Buffer](backend/activity-buffer/) · [Provider Error Formatter](backend/provider-errors/) · [Conversation History Cache](backend/conversation-cache/) · [Server-Sent Event Reader](backend/event-reader/) · [JSON to Stream Adapter](backend/json-to-stream/) · [History Retention Sweep](backend/history-retention/)

**[Automation](automation/)** · [Migrate Before Startup](automation/migrate-before-start/) · [Pending Migration Runner](automation/prisma-deploy/) · [Cloudflare Worker Deployment](automation/ci-cd/) · [Python Environment Preflight](automation/python-preflight/) · [Worker Watchdog](automation/worker-watchdog/) · [Bounded Output Collector](automation/output-collector/) · [Configuration Rollback](automation/rollback-watchdog/) · [Multi-File Publish Recovery](automation/publish-recovery/) · [Log Retention Planner](automation/log-retention/) · [Direct Migration Connection](automation/direct-connection/) · [Legacy Schema Repair](automation/schema-repair/) · [Changed-File Test Planner](automation/test-planner/) · [Worker Binding Injector](automation/worker-bindings/) · [Branch Deployment Queue](automation/branch-deployment-queue/) · [Post-Deploy Route Checks](automation/route-checks/) · [Scheduled Worker Handler](automation/scheduled-worker/) · [Theme Preview Renderer](automation/theme-preview/) · [Change-Only Asset Commit](automation/asset-commit/)

**[Containers](containers/)** · [One-Shot Migration Job](containers/migration-job/) · [Frontend Build Stage](containers/docker/) · [Database Readiness Gate](containers/compose/)

### Planned components

| Area | Not extracted yet |
| --- | --- |
| [Application](application/) | [Download manager](application/download-manager/) |
| [Infrastructure](infrastructure/) | [Terraform](infrastructure/terraform/) · [Networking](infrastructure/networking/) |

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
