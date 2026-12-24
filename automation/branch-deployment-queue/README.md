<h1><img src="assets/banner.svg" width="100%" alt="Branch Deployment Queue"></h1>

Group runs by Git ref and cancel superseded pull request checks while allowing a deployment to finish..

![Workflow event → Group key → PR update → Deployment](assets/architecture.svg)

## Use in your project

Copy [concurrency.yml](concurrency.yml) into your project. Merge the concurrency block into a GitHub Actions workflow at the top level. Give workflows distinct names. The active deployment can finish while a pending run may be superseded. This controls scheduling only.

## Local check

Run `python example.py` with Python 3.10+ beside the file. The [offline check](example.py) inspects the configuration and prints `Passed`. YAML checks use PyYAML. Test production services in a staging environment before deployment.

## Source

Adapted from [RaisanWall · .github/workflows/wall.yml line 16](https://github.com/4Raisan/RaisanWall/blob/d292d607f38148bc135f85bbfc92c941b4e9e57b/.github/workflows/wall.yml#L16) by Rashen Anupama (4Raisan). Inventory T039 · [MIT license](../../LICENSE).
