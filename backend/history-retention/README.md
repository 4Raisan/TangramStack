<h1><img src="assets/banner.svg" width="100%" alt="History Retention Sweep"></h1>

Prune minute, daily and legacy usage tables with cutoffs appropriate to each time resolution.

![Retention → Cutoff → SQLite → Summary](assets/architecture.svg)

## Use in your project

Copy [history_retention.py](history_retention.py) into your project. Use ISO calendar days and Unix seconds for UTC minute buckets. Pass a SQLite connection with the three usage tables shown below. The current day counts toward retention. Run inside your maintenance window and back up data before pruning.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import history_retention as api

from datetime import date
import sqlite3

db = sqlite3.connect(':memory:')
db.executescript('''
    CREATE TABLE usage(day TEXT);
    CREATE TABLE usage_legacy(day TEXT);
    CREATE TABLE usage_minute(minute INTEGER);
    INSERT INTO usage VALUES ('1970-01-01'), ('1970-01-02');
    INSERT INTO usage_minute VALUES (86340), (86400);
''')
assert api.prune(db, 2, date(1970, 1, 3)) == {'usage': 1, 'usage_legacy': 0, 'usage_minute': 1}
assert db.execute('SELECT minute FROM usage_minute').fetchone() == (86400,)
db.close()
print('Passed')
```

## Source

Adapted from [NetCroc · src/netcroc/history.py line 64](https://github.com/4Raisan/NetCroc/blob/64f2253805123c94abc9a3ca537cec261f15caba/src/netcroc/history.py#L64) by Rashen Anupama (4Raisan). Inventory T197 · [MIT license](../../LICENSE).
