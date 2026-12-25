import streaming_index as api

from io import BytesIO

data = '<p>é</p><a href="/a/">alpha</a><a>beta-2</a>'.encode()
assert list(api.projects(BytesIO(data), chunk=1)) == ['alpha', 'beta-2']
try:
    list(api.projects(BytesIO(data), budget=8))
except ValueError:
    pass
else:
    raise AssertionError('Expected byte limit')
print('Passed')
