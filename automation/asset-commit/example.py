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
