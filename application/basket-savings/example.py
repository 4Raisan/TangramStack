import basket_savings as api

result = api.summarize([('USD', 50, 75), ('USD', 0, None)], 'USD')
assert result == dict(currency='USD', original=75, current=50, savings=25)
try:
    api.summarize([('USD', 50, 75)], 'EUR')
except ValueError:
    pass
else:
    raise AssertionError('Mixed currencies')
print('Passed')
