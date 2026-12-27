import re


def encode(variables):
    entries = {}
    for key, value in variables.items():
        if not re.fullmatch('[A-Za-z_][A-Za-z_0-9]*', key) or '\0' in value:
            raise ValueError('Invalid environment variable')
        if key.upper() in entries:
            raise ValueError('Duplicate environment name')
        entries[key.upper()] = f'{key}={value}'
    return ('\0'.join(entries[k] for k in sorted(entries)) + '\0\0').encode('utf-16-le')
