<h1><img src="assets/banner.svg" width="100%" alt="Label Conflict Cleaner"></h1>

Remove blank examples, conflicting labels and duplicate texts and record how many rows each rule removed.

![Examples → Normalize → Group → Audit](assets/architecture.svg)

## Use in your project

Copy [label_conflict_cleaner.py](label_conflict_cleaner.py) into your project. Pass rows with integer IDs, text strings or None, and binary integer targets. It returns new rows ordered by ID and counts each removal once. Equal IDs keep their input order. URL replacement and case folding can combine semantically different texts.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import label_conflict_cleaner as api

rows = [dict(id=i, text=text, target=target) for i, text, target in [
    (7, 'LOOK https://one.test', 1), (1, 'Look  www.two.test', 1),
    (3, 'Fire', 0), (4, 'fire', 1), (5, '  ', 0), (6, 'ok', 4),
]]
kept, audit = api.clean(rows)
assert kept == [dict(id=1, text='Look httpurl', target=1)]
assert audit == dict(blank=1, invalid_target=1, conflict=2, duplicate=1)
assert sum(audit.values()) + len(kept) == len(rows)
assert rows[1]['text'] == 'Look  www.two.test'
print('Passed')
```

## Source

Adapted from [DisasterWatch · src/disasterwatch/data.py line 90](https://github.com/4Raisan/DisasterWatch/blob/0616cecb63847b350cfae42ec127819b179c3496/src/disasterwatch/data.py#L90) by Rashen Anupama (4Raisan). Inventory T212 · [MIT license](../../LICENSE).
