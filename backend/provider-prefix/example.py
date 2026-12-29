import provider_prefix as api

registry = {'p1': dict(name='Local', enabled=True), 'p2': dict(name='Alt', enabled=False)}
assert api.route('local:small:v2', registry) == ('p1', 'small:v2')
assert api.route('p1:model', registry) == ('p1', 'model')
try:
    api.route('p2:model', registry)
except ValueError:
    pass
else:
    raise AssertionError('Disabled provider selected')
print('Passed')
