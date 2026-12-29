class Cooldown:
    def __init__(self, db):
        self.db = db
        db.execute('CREATE TABLE IF NOT EXISTS alert_history (recipient TEXT NOT NULL, '
                   'item TEXT NOT NULL, sent INTEGER NOT NULL, PRIMARY KEY(recipient, item))')

    def ready(self, recipient, item, now, interval):
        if interval < 0:
            raise ValueError('Negative interval')
        row = self.db.execute('SELECT sent FROM alert_history WHERE recipient=? AND item=?',
                              (recipient, item)).fetchone()
        return row is None or now - row[0] >= interval

    def record(self, recipient, item, now):
        self.db.execute('INSERT INTO alert_history VALUES (?, ?, ?) '
                        'ON CONFLICT(recipient, item) DO UPDATE SET sent=max(sent, excluded.sent)',
                        (recipient, item, now))
