<h1><img src="../assets/containers.svg" width="100%" alt="Containers"></h1>

## Complete

| Component | Original project | Purpose |
| --- | --- | --- |
| [One-Shot Migration Job](migration-job/) | Luxora | Run a separate Prisma deployment job for the split services instead of coupling every cold start to schema changes.. |
| [Frontend Build Stage](docker/) | Luxora | Build the web bundle in a separate Docker stage and copy the compiled output into the server image.. |
| [Database Readiness Gate](compose/) | Luxora | Wait for a healthy database before starting the app and probe the app health route separately.. |
