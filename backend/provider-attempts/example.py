import provider_attempts as api

a, b = ('local', 'small'), ('remote', 'large')
assert api.attempts('chat', {'chat': [a, a, b]}) == [a, b]
try:
    api.attempts('unknown', {})
except KeyError:
    pass
else:
    raise AssertionError('Unknown route accepted')
print('Passed')
