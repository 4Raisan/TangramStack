import popup_wheel as api

events = []
bounds = (-100, 0, 0, 200)
assert api.forward(522, 0xff880000, (-20, 4), bounds, events.append)
assert not api.forward(522, 0, (0, 4), bounds, events.append)
assert events == [-120]
print('Passed')
