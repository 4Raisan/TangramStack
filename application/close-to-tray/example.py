import close_to_tray as api

events = []
for preference, ready in [(True, True), (True, False), (False, True), (False, False)]:
    api.close_window(preference, ready, hide=lambda: events.append('hide'),
                     quit=lambda: events.append('quit'))
assert events == ['hide', 'quit', 'quit', 'quit']
print('Passed')
