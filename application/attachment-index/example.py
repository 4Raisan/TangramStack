import attachment_index as api

find = api.index(['a/x', 'b/x', 'a/y'])
assert find('a/x') == 'a/x' and find('y') == 'a/y'
for label in ['x', 'z']:
    try:
        find(label)
    except LookupError:
        continue
    raise AssertionError(label)
print('Passed')
