import task_membership as api

import sqlite3

db = sqlite3.connect(':memory:')
db.executescript('''
    CREATE TABLE tasks(id INTEGER PRIMARY KEY, status TEXT);
    CREATE TABLE workers(task_id INTEGER, user_id INTEGER, UNIQUE(task_id, user_id));
    INSERT INTO tasks VALUES(1, 'open');
''')
with db:
    assert api.join(db, 1, 9)
    assert not api.join(db, 1, 9)
    db.execute("UPDATE tasks SET status='closed'")
    try:
        api.join(db, 1, 10)
    except ValueError:
        pass
    else:
        raise AssertionError("Closed task accepted")
db.close()
print('Passed')
