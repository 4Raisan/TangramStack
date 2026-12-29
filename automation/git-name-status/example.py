import git_name_status as api

assert api.changes(b'R100\0a\tb\0new\0D\0old\0') == [
    ('R100', 'a\tb', 'new'), ('D', 'old', None)]
assert api.changes(b'C080\0a\0b\0') == [('C080', 'a', 'b')]
try:
    api.changes(b'R100\0old\0')
except ValueError:
    pass
else:
    raise AssertionError('Missing destination accepted')
print('Passed')
