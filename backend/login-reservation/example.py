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
