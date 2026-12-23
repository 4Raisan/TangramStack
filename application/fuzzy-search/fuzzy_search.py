from difflib import get_close_matches


def search(query, names, limit=10):
    key = query.strip().casefold()
    if not key or limit < 1:
        return []
    index = {}
    for name in names:
        index.setdefault(name.casefold(), name)
    ranked = [key] if key in index else []
    if len(key) >= 4:
        span = 1 if len(key) < 7 else 2
        pool = [name for name in index if name != key and abs(len(name) - len(key)) <= span]
        ranked.extend(get_close_matches(key, pool, n=limit, cutoff=0.75))
    seen = set(ranked)
    for name in index:
        if len(ranked) >= limit:
            break
        if key in name and name not in seen:
            ranked.append(name)
    return [index[name] for name in ranked[:limit]]
