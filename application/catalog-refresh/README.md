<h1><img src="assets/banner.svg" width="100%" alt="Currency-Aware Catalog Refresh"></h1>

Reuse fresh product metadata across accounts and refresh when the price currency changes or the record expires.

![Product → Region → Age → Decision](assets/architecture.svg)

## Use in your project

Copy [catalog_refresh.py](catalog_refresh.py) into your project. Use the same clock and units for timestamps and maximum age. Refresh a missing, future-dated, expired or wrong-currency quote. Store each currency separately.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import catalog_refresh as api

quote = {'currency': 'USD', 'updated': 10}
assert not api.needs_refresh(quote, 'USD', 12)
assert api.needs_refresh(quote, 'EUR', 12)
assert api.needs_refresh(quote, 'USD', 3610)
assert api.needs_refresh(None, 'USD', 12)
print('Passed')
```

## Source

Adapted from Steama · `backend/src/jobs/cronJob.js` line 70 by Rashen Anupama (4Raisan). Inventory T277 · [MIT license](../../LICENSE).
