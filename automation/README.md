<h1><img src="../assets/automation.svg" width="100%" alt="Automation"></h1>

## Complete

| Component | Original project | Purpose |
| --- | --- | --- |
| [Migrate Before Startup](migrate-before-start/) | Luxora | Start a service only after the migration command succeeds. |
| [Pending Migration Runner](prisma-deploy/) | Luxora | Apply committed migrations with the project’s installed Prisma CLI. |
| [Cloudflare Worker Deployment](ci-cd/) | RaisanWall | Test and build on GitHub Actions, then deploy a Worker on main outside pull requests. |
| [Python Environment Preflight](python-preflight/) | PyPack | Detect OS-managed Python installations and read-only package directories. |
| [Worker Watchdog](worker-watchdog/) | J.E.A.N. | Combine cancellation, a deadline and inactivity into a reason for stopping or continuing a worker. |
| [Bounded Output Collector](output-collector/) | J.E.A.N. | Keep only a capped prefix with a truncation marker while continuing to drain the child process pipe. |
| [Configuration Rollback](rollback-watchdog/) | NetCroc | Restore a pending configuration after timeout only if its transaction still owns the change. |
| [Multi-File Publish Recovery](publish-recovery/) | 4Raisan | Restore a journaled snapshot after an interrupted update before trying the next group of generated files. |
| [Log Retention Planner](log-retention/) | J.E.A.N. | Select old logs by age and count before deleting anything. |
| [Direct Migration Connection](direct-connection/) | Luxora | Use an explicit direct URL or derive one from the Neon pooler hostname for migration locks. |
| [Legacy Schema Repair](schema-repair/) | Luxora | Add a missing version column only if absent after checking the baseline. |
| [Changed-File Test Planner](test-planner/) | Luxora | Classify changed paths into CI suites and expand coverage for structural changes. |
| [Worker Binding Injector](worker-bindings/) | RaisanWall | Validate the Wrangler config and insert D1 and KV identifiers from Actions secrets before a production build. |
| [Branch Deployment Queue](branch-deployment-queue/) | RaisanWall | Group runs by Git ref and cancel superseded pull request checks while allowing a deployment to finish.. |
| [Post-Deploy Route Checks](route-checks/) | RaisanWall | Request the homepage, feed, sitemap and robots file with retries and a timeout after deployment. |
| [Scheduled Worker Handler](scheduled-worker/) | RaisanWall | Route a Cloudflare scheduled event to a maintenance function while leaving web requests with Astro. |
| [Theme Preview Renderer](theme-preview/) | 4Raisan | Render SVG assets in controlled light and dark browser viewports for repeatable screenshots. |
| [Change-Only Asset Commit](asset-commit/) | 4Raisan | Stage only generated outputs and skip the bot commit and push when the staged diff is empty. |
| [Marked HTML Section Update](marked-section/) | Portfolio | Replace only the region between known markers and fail if they are missing. |
| [Git Rename and Copy Parser](git-name-status/) | Luxora | Parse Git name-status output and retain both paths for renames and copies. |
