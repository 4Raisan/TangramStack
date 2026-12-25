<h1><img src="assets/banner.svg" width="100%" alt="Duplicate-Safe Task Joining"></h1>

Prevent joining finished tasks and tolerate a concurrent duplicate membership insert.

![Task → Membership → Constraint → Result](assets/architecture.svg)

## Use in your project

Copy [task_membership.py](task_membership.py) into your project. Use SQLite with a unique task_id and user_id pair. Authorize the user first. The caller owns the transaction. A missing or closed task raises, while a repeat join returns False.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import task_membership as api

import sqlite3

db = sqlite3.connect(':memory:')
db.executescript('''
    CREATE TABLE tasks(id INTEGER PRIMARY KEY, status TEXT);
    CREATE TABLE workers(task_id INTEGER, user_id INTEGER, UNIQUE(task_id, user_id));
    INSERT INTO tasks VALUES(1, 'open');
''')
with db:
    assert api.join(db, 1, 9)
    assert not api.join(db, 1, 9)
    db.execute("UPDATE tasks SET status='closed'")
    try:
        api.join(db, 1, 10)
    except ValueError:
        pass
    else:
        raise AssertionError("Closed task accepted")
db.close()
print('Passed')
```

## Source

Adapted from [YakKeeper · src/lib/hub-tasks.ts line 56](https://github.com/4Raisan/YakKeeper/blob/50ea8b10362fb04a5246a28b185ae5d3eb791352/src/lib/hub-tasks.ts#L56) by Rashen Anupama (4Raisan). Inventory T108 · [MIT license](../../LICENSE).
