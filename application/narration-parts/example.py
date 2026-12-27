import narration_parts as api

assert api.partition(['intro', 'demo', 'end'], [[0, 1], [1, 2]]) == [['intro', 'demo'], ['end']]
try:
    api.partition(['missing'], [[]])
except ValueError:
    pass
else:
    raise AssertionError('Missing sentence accepted')
print('Passed')
