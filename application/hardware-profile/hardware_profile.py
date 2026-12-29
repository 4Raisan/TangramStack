def resolve(device, rules, fallback):
    model = device.get('model_name') or device.get('product') or ''
    for pattern, profile in rules:
        if pattern.search(model):
            return profile, 'model'
    return fallback(device), 'class'
