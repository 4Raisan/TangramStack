import subprocess


def command_line(argv):
    if isinstance(argv, str):
        raise TypeError('Expected a list of arguments')
    args = list(argv)
    if not args or not args[0] or '"' in args[0]:
        raise ValueError('Invalid executable')
    if any('\0' in arg for arg in args):
        raise ValueError('NUL inside argument')
    result = subprocess.list2cmdline(args)
    if len(result.encode('utf-16-le')) // 2 >= 32767:
        raise ValueError('Command line too long')
    return result
