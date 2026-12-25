import re


def seconds(clock):
    match = re.fullmatch(r'([0-9]+):([0-5][0-9]):([0-5][0-9])', clock)
    if not match:
        raise ValueError("Use H:MM:SS")
    h, m, s = map(int, match.groups())
    return h * 3600 + m * 60 + s


def follow(start, end):
    return start if not end or seconds(end) < seconds(start) else end


def interval(start, end):
    first, last = seconds(start), seconds(end)
    if last <= first:
        raise ValueError("End must be later than start")
    return first, last
