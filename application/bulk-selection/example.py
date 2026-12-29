import bulk_selection as api

assert api.state([1, 2], {1})['indeterminate']
assert api.state([], {5})['disabled']
assert api.state([1], {1, 5})['checked']
assert api.toggle([1, 2], {1, 5}, False) == {5}
assert api.toggle([1, 2], {5}, True) == {1, 2, 5}
print('Passed')
