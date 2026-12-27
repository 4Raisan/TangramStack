import provider_errors as api

assert api.format_error('messages', 'timeout')[0] == 504
status, body = api.format_error('chat', 'rate_limit')
assert status == 429 and body['error']['type'] == 'rate_limit_error'
assert 'private' not in str(api.format_error('chat', 'private'))
print('Passed')
