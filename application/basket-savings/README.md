<h1><img src="assets/banner.svg" width="100%" alt="Basket Savings Summary"></h1>

Aggregate list prices, sale prices and savings for a single currency.

![Basket → Validate → Totals → Summary](assets/architecture.svg)

## Use in your project

Copy [basket_savings.py](basket_savings.py) into your project. Pass (currency, sale, list price) tuples in integer minor units. A missing list price defaults to the sale price. A negative saving indicates a markup.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import basket_savings as api

result = api.summarize([('USD', 50, 75), ('USD', 0, None)], 'USD')
assert result == dict(currency='USD', original=75, current=50, savings=25)
try:
    api.summarize([('USD', 50, 75)], 'EUR')
except ValueError:
    pass
else:
    raise AssertionError('Mixed currencies')
print('Passed')
```

## Source

Adapted from Steama · `frontend/src/pages/Dashboard.jsx` line 371 by Rashen Anupama (4Raisan). Inventory T281 · [MIT license](../../LICENSE).
