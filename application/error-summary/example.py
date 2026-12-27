import error_summary as api

assert api.explain(TimeoutError())[0] == 'Request timed out'
assert api.explain(PermissionError())[0] == 'Access denied'
stopped = OSError()
stopped.winerror = 1062
assert api.explain(stopped, wifi=True)[0] == 'Wi-Fi unavailable'
assert 'private' not in str(api.explain(Exception('private')))
print('Passed')
