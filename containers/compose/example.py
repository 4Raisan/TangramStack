from pathlib import Path
import yaml
services = yaml.safe_load(Path('compose.yaml').read_text())['services']
assert services['app']['depends_on']['postgres']['condition'] == 'service_healthy'
assert all('healthcheck' in service for service in services.values())
print('Passed')
