import catalog_refresh as api

quote = {'currency': 'USD', 'updated': 10}
assert not api.needs_refresh(quote, 'USD', 12)
assert api.needs_refresh(quote, 'EUR', 12)
assert api.needs_refresh(quote, 'USD', 3610)
assert api.needs_refresh(None, 'USD', 12)
print('Passed')
