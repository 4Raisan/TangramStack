from math import isfinite
from random import shuffle
from statistics import median


def compare(resolvers, domains, measure, rounds=3, mix=shuffle):
    domains = tuple(domains)
    if not domains or not resolvers or type(rounds) is not int or rounds < 1:
        raise ValueError('Expected resolvers, domains and positive rounds')
    samples = {name: [] for name in resolvers}
    jobs = [(name, domain) for name in samples for domain in domains for _ in range(rounds)]
    mix(jobs)
    for name, domain in jobs:
        try:
            elapsed = measure(resolvers[name], domain)
        except (OSError, ValueError):
            continue
        if elapsed is not None and isfinite(elapsed) and elapsed >= 0:
            samples[name].append(elapsed)
    attempts = len(domains) * rounds
    rows = [
        dict(name=name, failures=attempts - len(values), attempts=attempts,
             median_ms=median(values) if values else None)
        for name, values in samples.items()
    ]
    return sorted(rows, key=lambda row: (row['failures'], row['median_ms'], row['name']))
