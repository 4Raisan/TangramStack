import byte_range as api

from io import BytesIO

def serve(request, timeout):
    assert request.get_header('Range') == 'bytes=2-4'
    response = BytesIO(b'cde')
    response.status = status
    response.headers = {'Content-Range': 'bytes 2-4/8'}
    return response

status = 206
url = 'https://example.org/file'
assert api.read_range(url, 8, 2, 4, opener=serve) == b'cde'
status = 200
try:
    api.read_range(url, 8, 2, 4, opener=serve)
except ValueError as error:
    assert 'range' in str(error)
else:
    raise AssertionError('Full response accepted')
print('Passed')
