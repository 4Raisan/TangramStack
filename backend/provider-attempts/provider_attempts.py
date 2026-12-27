def attempts(route, routes):
    primary, *fallbacks = routes[route]
    ordered = []
    for provider, model in [primary, *fallbacks]:
        if not provider or not model:
            raise ValueError('Incomplete provider target')
        target = (provider, model)
        if target not in ordered:
            ordered.append(target)
    return ordered
