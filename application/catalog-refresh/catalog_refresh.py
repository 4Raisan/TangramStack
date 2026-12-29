def needs_refresh(quote, currency, now, max_age=3600):
    if max_age < 0:
        raise ValueError('Negative cache lifetime')
    if not quote or quote.get('currency') != currency:
        return True
    stamp = quote.get('updated')
    return stamp is None or not 0 <= now - stamp < max_age
