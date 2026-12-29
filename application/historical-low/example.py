import historical_low as api

assert api.qualifies(500, 900, 'EUR', 500, 'EUR')
assert not api.qualifies(500, 500, 'EUR', 500, 'EUR')
assert not api.qualifies(500, 900, 'EUR', 500, 'USD')
assert not api.qualifies(500, 900, 'EUR', None, 'EUR')
print('Passed')
