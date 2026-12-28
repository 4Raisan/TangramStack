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
