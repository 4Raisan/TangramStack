import client_crop as api

bounds = (-500, 20, 0, 420)
assert api.crop_box(bounds, (-495, 50, -5, 415), (500, 400)) == (5, 30, 495, 395)
try:
    api.crop_box(bounds, (-501, 20, 0, 420), (500, 400))
except ValueError:
    pass
else:
    raise AssertionError("Invalid crop accepted")
print('Passed')
