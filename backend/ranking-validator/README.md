<h1><img src="assets/banner.svg" width="100%" alt="Ranked List Input Validator"></h1>

Validate a bounded ranking and reject repeated entries.

![List → Names → Identity → Output](assets/architecture.svg)

## Use in your project

Copy [ranking_validator.py](ranking_validator.py) into your project. Pass an ordered list of names and a maximum length. Comparison ignores case and repeated whitespace. Validate additional fields separately if your ranking includes scores or links.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import ranking_validator as api

assert api.ranking([' One ', 'Two']) == ['One', 'Two']
for items in ([], ['one', ' ONE '], [' '], ['a', 'b', 'c']):
    try:
        api.ranking(items, limit=2)
    except ValueError:
        continue
    raise AssertionError('Invalid ranking accepted')
print('Passed')
```

## Source

Adapted from [RaisanWall · src/lib/validation.ts line 203](https://github.com/4Raisan/RaisanWall/blob/d292d607f38148bc135f85bbfc92c941b4e9e57b/src/lib/validation.ts#L203) by Rashen Anupama (4Raisan). Inventory T255 · [MIT license](../../LICENSE).
