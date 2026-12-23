import window_position as api

area = (-1280, 0, 0, 720)
assert api.position((-50, 690, 300, 200), area) == (-300, 520)
assert api.position((-900, 0, 500, 300), area) == (-900, 0)
print('Passed')
