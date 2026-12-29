import largest_files as api

files = [('tiny', 1), ('first', 8), ('second', 8), ('large', 9)]
assert api.largest(iter(files), 2) == [('large', 9), ('first', 8)]
assert api.largest(files, 0) == []
assert api.largest([]) == []
print('Passed')
