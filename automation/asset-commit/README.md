<h1><img src="assets/banner.svg" width="100%" alt="Change-Only Asset Commit"></h1>

Stage only generated outputs and skip the bot commit and push when the staged diff is empty.

![Generated files → Git index → Compare → Commit](assets/architecture.svg)

## Use in your project

Copy [asset_commit.py](asset_commit.py) into your project. Run in a dedicated Git checkout with an existing commit, configured identity and a clean index. Supply literal paths to regular files. Set push=True only with a configured upstream. If a push fails, retry git push on the existing commit.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import asset_commit as api

from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess

with TemporaryDirectory() as tmp:
    def git(*args):
        subprocess.run(['git', *args], cwd=tmp, capture_output=True, check=True)

    git('init')
    git('config', 'user.email', 'demo@example.org')
    git('config', 'user.name', 'Example')
    git('config', 'commit.gpgsign', 'false')
    git('commit', '--allow-empty', '-m', 'Initialize test repository')
    Path(tmp, 'chart.svg').write_text('<svg/>')
    assert api.commit_assets(tmp, ['chart.svg'], 'Update chart')
    assert api.commit_assets(tmp, ['chart.svg'], 'Skip duplicate') is None
print('Passed')
```

## Source

Adapted from [4Raisan · .github/workflows/profile-assets.yml line 48](https://github.com/4Raisan/4Raisan/blob/dcf7b880785dbbc0a12bacf9ddedc26cfa9c1ab0/.github/workflows/profile-assets.yml#L48) by Rashen Anupama (4Raisan). Inventory T206 · [MIT license](../../LICENSE).
