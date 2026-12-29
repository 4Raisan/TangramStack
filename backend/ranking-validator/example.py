import ranking_validator as api

assert api.ranking([' One ', 'Two']) == ['One', 'Two']
for items in ([], ['one', ' ONE '], [' '], ['a', 'b', 'c']):
    try:
        api.ranking(items, limit=2)
    except ValueError:
        continue
    raise AssertionError('Invalid ranking accepted')
print('Passed')
