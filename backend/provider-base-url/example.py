import provider_base_url as api

assert api.base_url(' https://example.org/v1/chat/completions/ ') == 'https://example.org/v1'
assert api.base_url('http://localhost:8000/v2/messages', ['/messages']) == 'http://localhost:8000/v2'
print('Passed')
