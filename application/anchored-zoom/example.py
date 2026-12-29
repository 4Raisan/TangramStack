import anchored_zoom as api

assert api.zoom((1, 0, 0), (2, 3), 2) == (2, -2, -3)
assert api.zoom((2, 1, 1), (3, 5), 8, (4, 8)) == (4, 0, 0)
print('Passed')
