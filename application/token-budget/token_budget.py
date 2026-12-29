from fractions import Fraction


def estimate(counts, rates, budget):
    rates = [Fraction(r) for r in rates]
    budget = Fraction(budget)
    if len(counts) != 3 or len(rates) != 3 or min(*rates, budget) < 0:
        raise ValueError('Expected three rates and nonnegative amounts')
    if any(type(c) is not int or c < 0 for c in counts):
        raise ValueError('Invalid token counts')
    cost = sum(n * r for n, r in zip(counts, rates)) / 1_000_000
    return cost, budget // cost if cost else None
