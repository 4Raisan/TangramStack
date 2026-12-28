import wilson_interval as api

from math import isclose

low, high = api.wilson_interval(5, 10)
assert isclose(low, 0.23659, abs_tol=1e-5)
assert isclose(high, 0.76341, abs_tol=1e-5)
assert api.wilson_interval(0, 10)[0] == 0
assert api.wilson_interval(10, 10)[1] == 1
assert api.wilson_interval(0, 0) is None
print('Passed')
