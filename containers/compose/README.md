<h1><img src="assets/banner.svg" width="100%" alt="Database Readiness Gate"></h1>

Wait for a healthy database before starting the app and probe the app health route separately..

![PostgreSQL → Compose → Start app → HTTP health](assets/architecture.svg)

## Use in your project

Copy [compose.yaml](compose.yaml) into your project. Set POSTGRES_PASSWORD and APP_IMAGE. The app image must accept the PG environment variables and provide wget and a health route at port 5000. Run docker compose up -d --wait in a new project. Keep reconnect logic in the app for later outages.

## Local check

Run `python example.py` with Python 3.10+ beside the file. The [offline check](example.py) inspects the configuration and prints `Passed`. YAML checks use PyYAML. Test production services in a staging environment before deployment.

## Source

Adapted from [Luxora · docker-compose.yml line 41](https://github.com/4Raisan/Luxora/blob/cc2bc5b560f98ab9c428cd495a58e2bb70310048/docker-compose.yml#L41) by Rashen Anupama (4Raisan). Inventory T021 · [MIT license](../../LICENSE).
