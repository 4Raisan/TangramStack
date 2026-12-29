import visible_range as api

order = [9, 3, 5]
assert api.select(order, 5, 9) == (5, order)
assert api.select(order, 6, 3) == (3, [3])
assert api.select(order, 9, 3, cancelled=True) == (None, [])
print('Passed')
