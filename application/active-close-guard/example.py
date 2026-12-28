import active_close_guard as api

events = []
def request(active):
    return api.request_close(lambda: events.append('cancel'), lambda: active,
                             lambda: events.append('save'), lambda: events.append('close'),
                             lambda message: events.append('notice'))

assert not request(True)
assert events == ['cancel', 'notice']
assert request(False)
assert events[-3:] == ['cancel', 'save', 'close']
print('Passed')
