<h1><img src="assets/banner.svg" width="100%" alt="Accuracy Uncertainty Interval"></h1>

Return a Wilson interval for a binomial proportion so small evaluation sets show uncertainty.

![Counts → Estimate → Wilson → Return](assets/architecture.svg)

## Use in your project

Copy [wilson_interval.py](wilson_interval.py) into your project. Use integer counts and a positive z-score. The default approximates a 95% two-sided confidence interval. Zero trials return None. The binomial model assumes independent trials with a common success probability.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import wilson_interval as api

from math import isclose

low, high = api.wilson_interval(5, 10)
assert isclose(low, 0.23659, abs_tol=1e-5)
assert isclose(high, 0.76341, abs_tol=1e-5)
assert api.wilson_interval(0, 10)[0] == 0
assert api.wilson_interval(10, 10)[1] == 1
assert api.wilson_interval(0, 0) is None
print('Passed')
```

## Source

Adapted from [DisasterWatch · src/disasterwatch/metrics.py line 18](https://github.com/4Raisan/DisasterWatch/blob/0616cecb63847b350cfae42ec127819b179c3496/src/disasterwatch/metrics.py#L18) by Rashen Anupama (4Raisan). Inventory T216 · [MIT license](../../LICENSE).
