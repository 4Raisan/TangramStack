import folder_rollup as api

rows = [(None, 2, 1), (0, 10, 2), (1, 3, 1), (0, 5, 1)]
assert api.totals(rows) == [(20, 5, 4), (13, 3, 2), (3, 1, 1), (5, 1, 1)]
assert api.totals([]) == []
try:
    api.totals([(0, 1, 1)])
except ValueError:
    pass
else:
    raise AssertionError('Self reference')
print('Passed')
