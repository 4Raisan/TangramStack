import wishlist_sync as api

local = {1: 'books', 2: 'gifts'}
assert api.reconcile(local, [1, 3], 'new', complete=True) == {1: 'books', 3: 'new'}
assert api.reconcile(local, [], 'new') == local
assert api.reconcile(local, [], 'new', complete=True) == {}
print('Passed')
