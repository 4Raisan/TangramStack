import decision_record as api

import json

row = api.record('editor', 'save', 'allow', task='draft', outcome='saved')
assert 'directory' not in row
assert json.loads(json.dumps(row))['outcome'] == 'saved'
print('Passed')
