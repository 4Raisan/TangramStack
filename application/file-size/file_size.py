from decimal import Decimal, ROUND_HALF_UP, localcontext

UNITS = ('B', 'KiB', 'MiB', 'GiB', 'TiB', 'PiB', 'EiB', 'ZiB', 'YiB')


def display_size(count, decimals=1):
    if count is None:
        return 'Unknown'
    if type(count) is not int or count < 0:
        raise ValueError('Expected a nonnegative byte count')
    if type(decimals) is not int or not 0 <= decimals <= 6:
        raise ValueError('Expected zero to six decimal places')
    if count < 1024:
        return f'{count} B'
    with localcontext() as context:
        context.prec = len(str(count)) + 90
        unit = Decimal(1).scaleb(-decimals)
        value = Decimal(count)
        for suffix in UNITS[1:]:
            value /= 1024
            rounded = value.quantize(unit, rounding=ROUND_HALF_UP)
            if rounded < 1024 or suffix == UNITS[-1]:
                return f'{rounded:f} {suffix}'
