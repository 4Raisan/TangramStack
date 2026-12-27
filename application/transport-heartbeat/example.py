import transport_heartbeat as api

ticks = iter([10, 13, 15, 16])
connection = api.Heartbeat(lambda: next(ticks))
assert connection.silent_for() == 3
connection.beat()
assert connection.silent_for() == 1
print('Passed')
