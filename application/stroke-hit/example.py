import stroke_hit as api

layers = [('line', 2, [(0, 0), (10, 0)]), ('dot', 2, [(5, 0)])]
assert api.hit((5, 1), layers) == 'dot'
assert api.hit((3, 0), layers) == 'line'
assert api.hit((12, 0), layers) is None
print('Passed')
