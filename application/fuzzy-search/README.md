<h1><img src="assets/banner.svg" width="100%" alt="Fuzzy Name Search"></h1>

Rank approximate package names alongside direct search matches.

![Catalog names → Normalize → Rank matches → Suggestions](assets/architecture.svg)

## Use in your project

Copy [fuzzy_search.py](fuzzy_search.py) into your project. Pass an iterable of names. Exact matches lead, followed by close spellings and substring matches. Queries under four characters skip fuzzy matching. This scans the input on each call and returns suggestions for user review.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import fuzzy_search as api

names = ['Requests', 'requests', 'NumPy', 'pytest']
assert api.search('reqeusts', names) == ['Requests']
assert api.search('numpy', names, 1) == ['NumPy']
assert api.search('py', names) == ['NumPy', 'pytest']
assert api.search('', names) == []
print('Passed')
```

## Source

Adapted from [PyPack · pypack_setup.py line 742](https://github.com/4Raisan/PyPack/blob/791ba07197c761e2dd9dcdfcb83470dab149586e/pypack_setup.py#L742) by Rashen Anupama (4Raisan). Inventory T132 · [MIT license](../../LICENSE).
