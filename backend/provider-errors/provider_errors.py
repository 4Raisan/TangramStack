def format_error(protocol, category):
    status, message = {
        'timeout': (504, 'Provider timed out'),
        'rate_limit': (429, 'Try again later'),
        'unavailable': (503, 'Provider unavailable')
    }.get(category, (502, 'Provider request failed'))
    kind = 'rate_limit_error' if status == 429 else 'api_error'
    error = {'type': kind, 'message': message}
    if protocol == 'messages':
        return status, {'type': 'error', 'error': error}
    if protocol == 'chat':
        return status, {'error': error}
    raise ValueError('Unknown client protocol')
