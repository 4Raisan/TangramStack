<h1><img src="assets/banner.svg" width="100%" alt="Data Migration Dry Run"></h1>

Verify existing records and report migration counts with writes disabled before running a backfill.

![Source → Validation → Proposal → Report](assets/architecture.svg)

## Use in your project

Copy [migration_preview.py](migration_preview.py) into your project. Pass a bounded batch of plain dictionaries with unique string IDs. The transform receives a copy and must be side-effect free. A ValueError marks an invalid row. The report excludes field values. Apply any backfill separately after reviewing counts.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import migration_preview as api

def normalize(row):
    if not row.get('name'):
        raise ValueError('Missing name')
    row['name'] = row['name'].strip()
    return row

rows = [{'id': 'a', 'name': ' One '}, {'id': 'b', 'name': 'Two'}, {'id': 'c'}]
assert api.preview(rows, normalize) == {
    'verified': 2, 'unchanged': 1, 'pending': ['a'], 'invalid': ['c']
}
assert rows[0]['name'] == ' One '
print('Passed')
```

## Source

Adapted from [Luxora · backend/prisma/migrate-bank-accounts.js line 15](https://github.com/4Raisan/Luxora/blob/cc2bc5b560f98ab9c428cd495a58e2bb70310048/backend/prisma/migrate-bank-accounts.js#L15) by Rashen Anupama (4Raisan). Inventory T245 · [MIT license](../../LICENSE).
