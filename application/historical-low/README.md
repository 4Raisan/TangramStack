<h1><img src="assets/banner.svg" width="100%" alt="Historical Low Alert Rule"></h1>

Check that a discounted offer meets its previous low before alerting.

![Offer → Reference → Compare → Alert](assets/architecture.svg)

## Use in your project

Copy [historical_low.py](historical_low.py) into your project. Pass integer prices in matching minor units and explicit currency codes. Missing or incomparable benchmarks cannot trigger a verified low.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import historical_low as api

assert api.qualifies(500, 900, 'EUR', 500, 'EUR')
assert not api.qualifies(500, 500, 'EUR', 500, 'EUR')
assert not api.qualifies(500, 900, 'EUR', 500, 'USD')
assert not api.qualifies(500, 900, 'EUR', None, 'EUR')
print('Passed')
```

## Source

Adapted from Steama · `backend/src/jobs/cronJob.js` line 140 by Rashen Anupama (4Raisan). Inventory T278 · [MIT license](../../LICENSE).
