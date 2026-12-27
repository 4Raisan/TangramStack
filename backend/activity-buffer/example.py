import activity_buffer as api

log = api.Activity(2)
for name in ['open', 'read', 'close']:
    log.record({'event': name})
log.snapshot()[0]['event'] = 'edited'
assert [row['event'] for row in log.snapshot()] == ['read', 'close']
print('Passed')
