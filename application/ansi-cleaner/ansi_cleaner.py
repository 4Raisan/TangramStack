import re

_CONTROL = re.compile(
    r'(?:\x1b\]|\x9d)[^\x07\x1b\x9c]*(?:\x07|\x1b\\|\x9c)'
    r'|(?:\x1b\[|\x9b)[0-?]*[ -/]*[@-~]'
)


def clean(text):
    return _CONTROL.sub('', text)
