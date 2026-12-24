def reserve(db, key, now, limit=5, window=60):
    if not key or limit < 1 or window < 1:
        raise ValueError('Invalid limit or identity')
    start = now - now % window
    with db:
        row = db.execute('''
            INSERT INTO attempts(identity, start, count) VALUES (?, ?, 1)
            ON CONFLICT(identity) DO UPDATE SET
                count = CASE WHEN start < excluded.start THEN 1 ELSE count + 1 END,
                start = excluded.start
            WHERE start < excluded.start OR (start = excluded.start AND count < ?)
            RETURNING start
        ''', (key, start, limit)).fetchone()
    return row[0] if row else None


def clear(db, key, start):
    with db:
        db.execute('DELETE FROM attempts WHERE identity=? AND start=?', (key, start))
