import alert_cooldown as api

import sqlite3
import tempfile
from pathlib import Path

with tempfile.TemporaryDirectory() as tmp:
    path = Path(tmp) / 'history.db'
    db = sqlite3.connect(path)
    with db:
        api.Cooldown(db).record('r', 'book', 10)
    db.close()
    db = sqlite3.connect(path)
    alerts = api.Cooldown(db)
    assert not alerts.ready('r', 'book', 14, 5)
    assert alerts.ready('r', 'book', 15, 5)
    assert alerts.ready('s', 'book', 14, 5)
    db.close()
print('Passed')
