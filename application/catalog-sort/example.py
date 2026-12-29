import catalog_sort as api

a = {'order': 1, 'discount': 10, 'price': 2}
b = {'order': 0, 'discount': 20}
items = [a, b]
assert api.ordered(items) == [b, a]
assert api.ordered(items, 'price') == [a, b]
assert api.ordered(items, 'discount') == [b, a]
assert items == [a, b]
print('Passed')
