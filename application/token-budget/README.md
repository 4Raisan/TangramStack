<h1><img src="assets/banner.svg" width="100%" alt="Token Cost and Turn Budget"></h1>

Apply separate token rates to estimate the cost of one turn and how many fit a budget.

![Usage → Rates → Cost → Budget](assets/architecture.svg)

## Use in your project

Copy [token_budget.py](token_budget.py) into your project. Supply uncached input, cached input and output counts in that order, with corresponding rates per million in one currency. Use decimal strings for fractional prices. Zero cost has no finite budget limit.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import token_budget as api

from fractions import Fraction

cost, turns = api.estimate([1000, 2000, 500], ['1', '0.25', '3'], '0.01')
assert cost == Fraction(3, 1000) and turns == 3
assert api.estimate([0, 0, 0], [1, 2, 3], 10) == (0, None)
print('Passed')
```

## Source

Adapted from Codex Model Atlas · `index.html` line 76 by Rashen Anupama (4Raisan). Inventory T291 · [MIT license](../../LICENSE).
