def summarize(items, currency):
    original = current = 0
    for unit, sale, regular in items:
        if not currency or unit != currency:
            raise ValueError('Currency mismatch')
        if regular is None:
            regular = sale
        if any(type(x) is not int or x < 0 for x in (sale, regular)):
            raise ValueError('Expected nonnegative integer prices')
        original += regular
        current += sale
    return dict(currency=currency, original=original, current=current, savings=original-current)
