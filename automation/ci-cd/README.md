<h1><img src="assets/banner.svg" width="100%" alt="Cloudflare Worker Deployment"></h1>

Test and build on GitHub Actions, then deploy a Worker on main outside pull requests.

![Push or PR → Test and build → Main push only → Worker deploy](assets/architecture.svg)

## Use in your project

Copy [worker.yml](worker.yml) into your project. Copy worker.yml to .github/workflows/ in a Worker project with package-lock.json, local Wrangler, test and build scripts and Wrangler configuration. Set CLOUDFLARE_ACCOUNT_ID and a scoped CLOUDFLARE_API_TOKEN as repository secrets. The local check inspects the workflow without deploying.

## Run the example

Use Python 3.10+ with PyYAML for the local check and Node.js 24 for the workflow. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python


from pathlib import Path
import yaml

job = yaml.load(Path('worker.yml').read_text(), Loader=yaml.BaseLoader)['jobs']['worker']
steps = job['steps']
assert [s['run'] for s in steps[2:5]] == ['npm ci', 'npm test', 'npm run build']
assert steps[-1]['if'] == "github.event_name == 'push' && github.ref == 'refs/heads/main'"
assert all('env' not in step for step in steps[:-1])
print('Passed')
```

## Source

Adapted from [RaisanWall · .github/workflows/wall.yml line 49](https://github.com/4Raisan/RaisanWall/blob/d292d607f38148bc135f85bbfc92c941b4e9e57b/.github/workflows/wall.yml#L49) by Rashen Anupama (4Raisan). Inventory T037 · [MIT license](../../LICENSE).
