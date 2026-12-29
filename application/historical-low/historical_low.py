def qualifies(price, regular, currency, low, low_currency):
    if not currency or currency != low_currency:
        return False
    if any(type(x) is not int or x < 0 for x in (price, regular, low)):
        return False
    return price < regular and price <= low
