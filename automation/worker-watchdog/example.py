import worker_watchdog as api

state = dict(running=True, cancelled=False, now=10, deadline=20, heartbeat=5)
assert api.verdict(**state, idle=5) == 'idle'
assert api.verdict(**state) == 'continue'
assert api.verdict(**dict(state, cancelled=True, now=22)) == 'cancelled'
print('Passed')
