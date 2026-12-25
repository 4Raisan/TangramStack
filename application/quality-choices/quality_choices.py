def heights(formats, allow=lambda item: True):
    separate, combined = set(), set()
    for item in formats:
        if item.get('vcodec') in (None, '', 'none') or not allow(item):
            continue
        value = item.get('height')
        if type(value) is int and value > 0:
            target = separate if item.get('acodec') == 'none' else combined
            target.add(value)
    return sorted(separate or combined, reverse=True)
