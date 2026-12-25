import basis_point_fee as api

assert api.fee(100, 250) == 3
assert api.fee(99, 250) == 2
assert api.fee(10**18, 10000) == 10**18
assert api.fee(0, 2000) == 0
print('Passed')
