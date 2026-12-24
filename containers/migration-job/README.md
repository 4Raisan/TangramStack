<h1><img src="assets/banner.svg" width="100%" alt="One-Shot Migration Job"></h1>

Run a separate Prisma deployment job for the split services instead of coupling every cold start to schema changes..

![Compose profile → App image → Run migrations → Exit status](assets/architecture.svg)

## Use in your project

Copy [migrate.yaml](migrate.yaml) into your project. Set APP_IMAGE to your built image with Prisma installed at the work directory and DIRECT_URL to the migration connection. Run docker compose -f migrate.yaml run --rm migrate before releasing services. Use the exit status to stop deployment on failure.

## Local check

Run `python example.py` with Python 3.10+ beside the file. The [offline check](example.py) inspects the configuration and prints `Passed`. YAML checks use PyYAML. Test production services in a staging environment before deployment.

## Source

Adapted from [Luxora · docker-compose.services.yml line 73](https://github.com/4Raisan/Luxora/blob/cc2bc5b560f98ab9c428cd495a58e2bb70310048/docker-compose.services.yml#L73) by Rashen Anupama (4Raisan). Inventory T019 · [MIT license](../../LICENSE).
