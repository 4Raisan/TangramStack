<h1><img src="assets/banner.svg" width="100%" alt="Transactional Cleanup Queue"></h1>

Queue detached media keys in the same D1 batch only if the corresponding update won.

![Versioned row → SQL update → Queue inserts → Commit](assets/architecture.svg)

## Use in your project

Copy [transactional_cleanup.py](transactional_cleanup.py) into your project. Use a dedicated SQLite connection with the schema in the example. The caller computes detached keys from the matching post version. Confirm references again before deleting any object. A stale version returns False.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import transactional_cleanup as api

import sqlite3
db = sqlite3.connect(':memory:')
db.executescript('''
CREATE TABLE posts(id INTEGER PRIMARY KEY, version INTEGER, body TEXT);
CREATE TABLE media_cleanup(key TEXT PRIMARY KEY, state TEXT);
INSERT INTO posts VALUES(1, 2, 'old');
''')
assert not api.detach(db, 1, 1, 'new', ['wrong'])
assert api.detach(db, 1, 2, 'new', ['old', 'old'])
assert db.execute('SELECT key FROM media_cleanup').fetchall() == [('old',)]
db.close()
print('Passed')
```

## Source

Adapted from [RaisanWall · src/lib/offer-lifecycle.ts line 87](https://github.com/4Raisan/RaisanWall/blob/d292d607f38148bc135f85bbfc92c941b4e9e57b/src/lib/offer-lifecycle.ts#L87) by Rashen Anupama (4Raisan). Inventory T043 · [MIT license](../../LICENSE).
