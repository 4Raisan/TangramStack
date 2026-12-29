def choose(providers, skill, area, start, end):
    if end <= start:
        raise ValueError('Invalid booking interval')
    best = None
    for person in providers:
        if not person['available'] or skill not in person['skills'] or area not in person['areas']:
            continue
        if any(a < end and start < b for a, b in person['busy']):
            continue
        if best is None or person['workload'] < best['workload']:
            best = person
    return None if best is None else best['id']
