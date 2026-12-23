<h1><img src="assets/banner.svg" width="100%" alt="Per-App Usage Grouping"></h1>

Combine traffic sources under an application identity, filter tiny totals and sort by combined usage.

![Usage rows → Map sources → Sum and filter → Ranked apps](assets/architecture.svg)

## Use in your project

Copy [usage_grouping.py](usage_grouping.py) into your project. Pass rows of (source, received bytes, sent bytes) from the same sampling interval. Return a stable grouping key and display label from identify. Distinguish unrelated executables that share a filename. Use byte deltas for cumulative counters.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import usage_grouping as api

def identify(source):
    name = source.split('/')[0]
    return name.casefold(), name

rows = [('Editor/1', 10, 2), ('Browser/1', 7, 3),
        ('Browser/2', 5, 4), ('Other/1', 1, 0)]
apps = api.aggregate(rows, identify, minimum=10)
assert [app.label for app in apps] == ['Browser', 'Editor']
assert apps[0].total == 19
assert apps[0].sources == {'Browser/1', 'Browser/2'}
print('Passed')
```

## Source

Adapted from [NetCroc · src/netcroc/app_names.py line 84](https://github.com/4Raisan/NetCroc/blob/64f2253805123c94abc9a3ca537cec261f15caba/src/netcroc/app_names.py#L84) by Rashen Anupama (4Raisan). Inventory T193 · [MIT license](../../LICENSE).
