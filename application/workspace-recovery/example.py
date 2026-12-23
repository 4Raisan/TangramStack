import workspace_recovery as api

minimum, bounds = api.recover((1300, 50, 1024, 800), (0, 0, 640, 480))
assert minimum == (640, 480)
assert bounds == (0, 0, 640, 480)
print('Passed')
