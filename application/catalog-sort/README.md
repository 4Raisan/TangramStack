<h1><img src="assets/banner.svg" width="100%" alt="Selectable Catalog Sorting"></h1>

Switch between user order, discount and price without losing manual positions.

![Products → Mode → Order → View](assets/architecture.svg)

## Use in your project

Copy [catalog_sort.py](catalog_sort.py) into your project. Use numeric order, price and discount fields. Sort prices within a single currency. Missing values stay last, and stable ties preserve input order.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import catalog_sort as api

a = {'order': 1, 'discount': 10, 'price': 2}
b = {'order': 0, 'discount': 20}
items = [a, b]
assert api.ordered(items) == [b, a]
assert api.ordered(items, 'price') == [a, b]
assert api.ordered(items, 'discount') == [b, a]
assert items == [a, b]
print('Passed')
```

## Source

Adapted from Steama · `frontend/src/pages/Dashboard.jsx` line 334 by Rashen Anupama (4Raisan). Inventory T280 · [MIT license](../../LICENSE).
