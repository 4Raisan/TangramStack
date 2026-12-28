import clock_stepping as api

assert api.step(3599, 'seconds', 1) == (3600, (1, 0, 0))
assert api.step(3600, 'minutes', -1) == (3540, (0, 59, 0))
assert api.step(0, 'hours', -1)[0] == 0
assert api.step(50, 'minutes', 1, maximum=60)[0] == 60
print('Passed')
