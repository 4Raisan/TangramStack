import counter_rates as api

meter = api.Rates()
assert meter.sample({'wifi': (4, 10)}, 1) == {}
assert meter.sample({'wifi': (8, 12)}, 3)['wifi'] == (2, 1)
assert meter.sample({'wifi': (1, 14)}, 4)['wifi'] == (0, 0)
print('Passed')
