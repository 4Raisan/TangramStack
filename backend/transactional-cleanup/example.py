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
