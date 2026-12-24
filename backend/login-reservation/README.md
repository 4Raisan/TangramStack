<h1><img src="assets/banner.svg" width="100%" alt="Login Attempt Reservation"></h1>

Reserve a login attempt in D1 before authentication and clear the counter after success.

![Trusted key → Atomic upsert → Limit check → Success](assets/architecture.svg)

## Use in your project

Copy [login_reservation.py](login_reservation.py) into your project. Use SQLite 3.35+ with a dedicated connection and the schema below. Supply a pseudonymous account or client key. Reserve before checking credentials. Clear the matching window on success. Prune expired keys periodically. Fixed windows allow boundary bursts.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import login_reservation as api

import sqlite3
db = sqlite3.connect(':memory:')
db.execute('CREATE TABLE attempts(identity TEXT PRIMARY KEY, start INTEGER, count INTEGER)')
first = api.reserve(db, 'a', 61, limit=1)
assert first == 60
assert api.reserve(db, 'a', 62, limit=1) is None
assert api.reserve(db, 'a', 121, limit=1) == 120
api.clear(db, 'a', first)
assert api.reserve(db, 'a', 122, limit=1) is None
db.close()
print('Passed')
```

## Source

Adapted from [RaisanWall · src/lib/db.ts line 257](https://github.com/4Raisan/RaisanWall/blob/d292d607f38148bc135f85bbfc92c941b4e9e57b/src/lib/db.ts#L257) by Rashen Anupama (4Raisan). Inventory T048 · [MIT license](../../LICENSE).
