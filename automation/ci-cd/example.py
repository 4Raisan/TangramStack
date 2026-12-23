from pathlib import Path
import yaml

job = yaml.load(Path('worker.yml').read_text(), Loader=yaml.BaseLoader)['jobs']['worker']
steps = job['steps']
assert [s['run'] for s in steps[2:5]] == ['npm ci', 'npm test', 'npm run build']
assert steps[-1]['if'] == "github.event_name == 'push' && github.ref == 'refs/heads/main'"
assert all('env' not in step for step in steps[:-1])
print('Passed')
