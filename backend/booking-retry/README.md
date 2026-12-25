<h1><img src="assets/banner.svg" width="100%" alt="Booking Retry Lookup"></h1>

Reuse a booking result only when customer, resource, key and normalized request data match.

![Request → Scope → Payload → Result](assets/architecture.svg)

## Use in your project

Copy [booking_retry.py](booking_retry.py) into your project. Persist normalized JSON with a unique customer, resource and retry key. Use only validated JSON values such as integer cents and UTC strings. Record the result in the same transaction as the booking.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import booking_retry as api

import sqlite3

db = sqlite3.connect(':memory:')
db.execute('CREATE TABLE retries(customer,resource,token,payload,result, UNIQUE(customer,resource,token))')
db.execute('INSERT INTO retries VALUES (?,?,?,?,?)', (2, 'ride', 'a', api.canonical({'seat': 3}), 8))
assert api.lookup(db, 2, 'ride', 'a', {'seat': 3}) == 8
assert api.lookup(db, 3, 'ride', 'a', {'seat': 3}) is None
try:
    api.lookup(db, 2, 'ride', 'a', {'seat': 4})
except ValueError:
    pass
else:
    raise AssertionError('Changed payload accepted')
db.close()
print('Passed')
```

## Source

Adapted from [Sprinkle · src/lib/bookings.ts line 34](https://github.com/4Raisan/Sprinkle/blob/46decd97a0d163bc147eaf8f6d288a10ad9462af/src/lib/bookings.ts#L34) by Rashen Anupama (4Raisan). Inventory T109 · [MIT license](../../LICENSE).
