import token_budget as api

from fractions import Fraction

cost, turns = api.estimate([1000, 2000, 500], ['1', '0.25', '3'], '0.01')
assert cost == Fraction(3, 1000) and turns == 3
assert api.estimate([0, 0, 0], [1, 2, 3], 10) == (0, None)
print('Passed')
