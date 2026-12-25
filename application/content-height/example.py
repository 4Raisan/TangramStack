import content_height as api

assert api.desired_height(999, 800, 600) == 752
assert api.desired_height(200, 800, 200) is None
assert api.desired_height(40, 180, 400) == 132
print('Passed')
