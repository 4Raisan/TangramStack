<h1><img src="assets/banner.svg" width="100%" alt="Atomic Result Recording"></h1>

Insert the booking and store its retry key together so one cannot commit without the other.

![SQLite → Booking → Retry key → Release](assets/architecture.svg)

## Use in your project

Copy [atomic_booking.py](atomic_booking.py) into your project. Use a SQLite connection and a unique constraint on customer, resource and token. Pass canonical request JSON. A savepoint can nest inside your transaction. On duplicate key, look up the winning request before responding.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import atomic_booking as api

import sqlite3

db = sqlite3.connect(':memory:')
db.executescript('''
    CREATE TABLE bookings(id INTEGER PRIMARY KEY, customer, resource, payload);
    CREATE TABLE retries(customer,resource,token,payload,result, UNIQUE(customer,resource,token));
''')
assert api.record(db, 2, 'room', 'a', '{}') == 1
try:
    api.record(db, 2, 'room', 'a', '{}')
except sqlite3.IntegrityError:
    pass
assert db.execute('SELECT COUNT(*) FROM bookings').fetchone() == (1,)
db.close()
print('Passed')
```

## Source

Adapted from [Sprinkle · src/lib/bookings.ts line 81](https://github.com/4Raisan/Sprinkle/blob/46decd97a0d163bc147eaf8f6d288a10ad9462af/src/lib/bookings.ts#L81) by Rashen Anupama (4Raisan). Inventory T111 · [MIT license](../../LICENSE).
