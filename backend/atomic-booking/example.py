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
