import rollback_watchdog as api

state = {'transaction': 'a', 'state': 'pending'}
def restore(token):
    if state == {'transaction': token, 'state': 'pending'}:
        state['state'] = 'restored'
        return True
    return False

assert not api.watchdog('b', state.copy, restore, timeout=0)
assert api.watchdog('a', state.copy, restore, timeout=0)
assert state['state'] == 'restored'
print('Passed')
