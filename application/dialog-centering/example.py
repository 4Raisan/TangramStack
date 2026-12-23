import dialog_centering as api

def monitor(x, y):
    assert (x, y) == (-400, 200)
    return -800, 0, 0, 600

parent = (-500, 100, 200, 200)
assert api.center(parent, monitor, (400, 300))[1] == (-600, 150, 400, 300)
assert api.center(parent, monitor, (900, 700), (850, 640)) == ((800, 600), (-800, 0, 800, 600))
print('Passed')
