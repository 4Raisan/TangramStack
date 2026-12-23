from urllib.parse import urlsplit
from urllib.request import Request, urlopen


def read_range(url, size, start, end, *, opener=urlopen, timeout=15):
    if urlsplit(url).scheme != 'https':
        raise ValueError('HTTPS required')
    if any(type(n) is not int for n in (size, start, end)):
        raise TypeError('Expected integer byte positions')
    if not 0 <= start <= end < size or end - start >= 1024 * 1024:
        raise ValueError('Invalid or oversized range')
    count = end - start + 1
    request = Request(url, headers={'Range': f'bytes={start}-{end}', 'Accept-Encoding': 'identity'})
    with opener(request, timeout=timeout) as response:
        headers = response.headers
        if response.status != 206 or headers.get('Content-Range') != f'bytes {start}-{end}/{size}':
            raise ValueError('Unexpected range response')
        if headers.get('Content-Encoding', 'identity').lower() != 'identity':
            raise ValueError('Compressed range')
        if int(headers.get('Content-Length', count)) != count:
            raise ValueError('Incorrect content length')
        data = response.read(count + 1)
        if len(data) != count:
            raise ValueError('Incorrect byte count')
        return data
