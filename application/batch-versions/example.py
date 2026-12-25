import batch_versions as api

missing = 'uninstalled-example-8b51a697'
result = api.versions(['pip', missing, 'pip'])
assert len(result) == 2 and result[missing] is None
assert 'pip' in result
print('Passed')
