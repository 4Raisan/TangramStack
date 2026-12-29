import comparison_bars as api

assert api.widths([1, 4, None]) == [25, 100, None]
assert api.widths([0, 0]) == [0, 0]
assert api.widths([]) == []
print('Passed')
