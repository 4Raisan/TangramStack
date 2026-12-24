<h1><img src="assets/banner.svg" width="100%" alt="Frontend Build Stage"></h1>

Build the web bundle in a separate Docker stage and copy the compiled output into the server image..

![Frontend source → Builder image → Runtime image → Start server](assets/architecture.svg)

## Use in your project

Copy [Dockerfile](Dockerfile) into your project. Use a repository with frontend and backend npm lockfiles. The frontend build writes dist and the backend serves /app/frontend/dist via npm start. Exclude node_modules, environment files and credentials in .dockerignore. Run docker build -t local-app . from the root. Pass only public values as build arguments.

## Local check

Run `python example.py` with Python 3.10+ beside the file. The [offline check](example.py) inspects the configuration and prints `Passed`. YAML checks use PyYAML. Test production services in a staging environment before deployment.

## Source

Adapted from [Luxora · Dockerfile line 2](https://github.com/4Raisan/Luxora/blob/cc2bc5b560f98ab9c428cd495a58e2bb70310048/Dockerfile#L2) by Rashen Anupama (4Raisan). Inventory T020 · [MIT license](../../LICENSE).
