def ranking(items, limit=50, max_chars=100):
    if not isinstance(items, list) or not 1 <= len(items) <= limit:
        raise ValueError('Invalid ranking length')
    names = []
    seen = set()
    for item in items:
        if not isinstance(item, str):
            raise ValueError('Expected a name')
        name = ' '.join(item.split())
        key = name.casefold()
        if not name or len(name) > max_chars or key in seen:
            raise ValueError('Empty, repeated or oversized name')
        seen.add(key)
        names.append(name)
    return names
