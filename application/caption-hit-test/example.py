import caption_hit_test as api

strip = (0, 0, 400, 32)
controls = [(360, 0, 400, 32)]
assert api.hit_test(1, (30, 16), strip, controls) == 2
assert api.hit_test(1, (360, 16), strip, controls) == 1
assert api.hit_test(10, (0, 3), strip, controls) == 10
print('Passed')
