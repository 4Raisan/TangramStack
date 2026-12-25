import logical_height as api

assert api.logical_height((0, -1080, 1920, 0), 900, 600) == 720
assert api.logical_height((0, 40, 1920, 1080), 500, 500) == 1040
print('Passed')
