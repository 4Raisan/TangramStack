import camera_coordinates as api

assert api.project((0.5, 0.5), (16, 9), (10, 10)) == (5, 5)
assert api.project((0, 1), (20, 10), (10, 10)) == (15, 10)
print('Passed')
