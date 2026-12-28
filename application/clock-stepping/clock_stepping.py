def step(seconds, field, amount, maximum=35_999_999):
    if any(type(v) is not int for v in (seconds, amount, maximum)) or maximum < 0:
        raise ValueError('Expected whole seconds and a nonnegative limit')
    units = {'hours': 3600, 'minutes': 60, 'seconds': 1}
    if field not in units:
        raise ValueError('Unknown clock field')
    total = max(0, min(maximum, seconds + units[field] * amount))
    hours, remainder = divmod(total, 3600)
    minutes, seconds = divmod(remainder, 60)
    return total, (hours, minutes, seconds)
