import linked_times as api

assert api.follow('0:01:00', '0:00:30') == '0:01:00'
assert api.interval('0:00:20', '0:01:00') == (20, 60)
for end in ['0:00:00', '0:60:00']:
    try:
        api.interval('0:00:00', end)
    except ValueError:
        continue
    raise AssertionError(end)
print('Passed')
