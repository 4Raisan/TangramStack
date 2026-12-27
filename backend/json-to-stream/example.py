import json_to_stream as api

import json

reply = {'choices': [{'message': {'content': 'one\ntwo'}}]}
text = api.stream(reply)
assert text.endswith('data: [DONE]\n\n')
assert json.loads(text.splitlines()[0][6:])['choices'][0]['delta'] == {'content': 'one\ntwo'}
print('Passed')
