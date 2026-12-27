import resolver_comparison as api

timings = {'fast': iter([1, None]), 'stable': iter([8, 12]), 'offline': iter([None, None])}
rows = api.compare(timings, ['example.org'], lambda samples, domain: next(samples), rounds=2)
assert [row['name'] for row in rows] == ['stable', 'fast', 'offline']
assert rows[0]['median_ms'] == 10
assert rows[-1]['failures'] == 2 and rows[-1]['median_ms'] is None
print('Passed')
