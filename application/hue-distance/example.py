import hue_distance as api

assert api.distance((255, 0, 4), (255, 4, 0)) < 2
assert api.distance((0, 0, 0), (255, 0, 0)) is None
assert api.distance((255, 0, 0), (0, 255, 255)) == 180
print('Passed')
