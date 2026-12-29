import scene_timeline as api

seek = api.timeline([2, 3, 4])
assert seek(-1) == (0, 0)
assert seek(2) == (1, 0)
assert seek(15) == (2, 4)
assert seek(4) == (1, 2)
print('Passed')
