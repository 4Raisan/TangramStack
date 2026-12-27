from urllib.parse import urlsplit


def base_url(raw, suffixes=('/chat/completions', '/models')):
    url = urlsplit(raw.strip())
    if url.scheme not in ('http', 'https') or not url.hostname or url.username is not None:
        raise ValueError('Expected a provider URL without credentials')
    if url.query or url.fragment or url.port == 0:
        raise ValueError('Invalid provider base')
    path = url.path.rstrip('/')
    for suffix in suffixes:
        if suffix.startswith('/') and path.endswith(suffix):
            path = path.removesuffix(suffix).rstrip('/')
            break
    return url._replace(path=path).geturl()
