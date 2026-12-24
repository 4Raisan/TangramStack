from pathlib import Path
import yaml
job = yaml.safe_load(Path('migrate.yaml').read_text())['services']['migrate']
assert job['command'][:2] == ['migrate', 'deploy']
assert job['profiles'] == ['tools'] and job['restart'] == 'no'
print('Passed')
