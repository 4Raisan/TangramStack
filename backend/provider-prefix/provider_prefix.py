def route(reference, providers):
    prefix, separator, model = reference.partition(':')
    prefix, model = prefix.strip(), model.strip()
    if not separator or not prefix or not model:
        raise ValueError('Use provider:model')
    if prefix in providers:
        if providers[prefix]['enabled'] is not True:
            raise ValueError('Disabled provider')
        return prefix, model
    matches = [key for key, item in providers.items()
               if item['enabled'] is True and item['name'].casefold() == prefix.casefold()]
    if len(matches) != 1:
        raise ValueError('Unknown or ambiguous provider')
    return matches[0], model
