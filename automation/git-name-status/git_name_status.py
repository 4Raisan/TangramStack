import os
import re


def changes(raw):
    if not raw:
        return []
    if not raw.endswith(b'\0'):
        raise ValueError('Truncated Git output')
    fields = iter(raw[:-1].split(b'\0'))
    result = []
    for token in fields:
        if not re.fullmatch(rb'[ACDMRTUXB][0-9]*', token):
            raise ValueError('Invalid Git status')
        status = token.decode('ascii')
        paired = status[0] in 'RC'
        first = next(fields, None)
        second = next(fields, None) if paired else first
        if not first or not second:
            raise ValueError('Missing path')
        old = os.fsdecode(first) if paired or status == 'D' else None
        new = None if status == 'D' else os.fsdecode(second)
        result.append((status, old, new))
    return result
