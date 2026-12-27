import spoken_controls as api

assert api.control(' TASK  status?', True) == 'status'
assert api.control('stop task', False) is None
assert api.control('do not cancel task', True) is None
assert api.control('stop task', True) == 'cancel'
print('Passed')
