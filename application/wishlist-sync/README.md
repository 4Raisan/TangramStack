<h1><img src="assets/banner.svg" width="100%" alt="Wishlist Reconciliation"></h1>

Compare remote membership with local categories and preserve user organization.

![Snapshot → Compare → Preserve → Plan](assets/architecture.svg)

## Use in your project

Copy [wishlist_sync.py](wishlist_sync.py) into your project. Pass an ID-to-category map and remote IDs. Mark the snapshot complete only after every page succeeds. Apply the returned replacement map in a transaction.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import wishlist_sync as api

local = {1: 'books', 2: 'gifts'}
assert api.reconcile(local, [1, 3], 'new', complete=True) == {1: 'books', 3: 'new'}
assert api.reconcile(local, [], 'new') == local
assert api.reconcile(local, [], 'new', complete=True) == {}
print('Passed')
```

## Source

Adapted from Steama · `backend/src/jobs/cronJob.js` line 50 by Rashen Anupama (4Raisan). Inventory T276 · [MIT license](../../LICENSE).
