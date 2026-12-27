def discover(fetch, endpoint, collection='data', field='id'):
    entries = fetch(endpoint)[collection]
    if not isinstance(entries, list):
        raise ValueError('Expected a model list')
    names = {}
    for entry in entries:
        value = entry[field]
        if not isinstance(value, str) or not value.strip():
            raise ValueError('Invalid model identifier')
        names[value.strip()] = None
    return list(names)
