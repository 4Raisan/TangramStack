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
