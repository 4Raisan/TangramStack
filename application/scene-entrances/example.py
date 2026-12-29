import scene_entrances as api

assert api.entrance(0, 2, 1) == (0, 30)
assert api.entrance(0.5, 0, 1, distance=40) == (0.5, 5)
assert api.entrance(5, 1, 1) == (1, 0)
print('Passed')
