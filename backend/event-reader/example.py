import event_reader as api

events = []
api.read_events([': ping', 'event: delta', 'data: a', 'data: b', '', 'data: partial'],
                lambda name, data: events.append((name, data)))
assert events == [('delta', 'a\nb')]
print('Passed')
