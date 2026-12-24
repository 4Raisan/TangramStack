from pathlib import Path
import yaml
block = yaml.safe_load(Path('concurrency.yml').read_text())['concurrency']
assert 'github.ref' in block['group'] and 'github.workflow' in block['group']
assert "github.event_name == 'pull_request'" in block['cancel-in-progress']
print('Passed')
