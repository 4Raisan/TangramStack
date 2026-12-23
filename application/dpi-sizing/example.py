import dpi_sizing as api

assert api.fit_client((1920, 1080), 144) == (972, 1008)
assert api.fit_client((400, 320), 96) == (376, 272)
print('Passed')
