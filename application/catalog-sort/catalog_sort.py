def ordered(items, mode='manual'):
    field = {'manual': 'order', 'price': 'price', 'discount': 'discount'}[mode]

    def key(item):
        value = item.get(field)
        if value is None:
            return True, 0
        return False, -value if mode == 'discount' else value

    return sorted(items, key=key)
