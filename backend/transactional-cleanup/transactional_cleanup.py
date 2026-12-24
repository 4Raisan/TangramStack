def detach(db, post_id, version, body, keys):
    if db.in_transaction:
        raise RuntimeError('Expected an idle connection')
    db.execute('BEGIN IMMEDIATE')
    try:
        result = db.execute('UPDATE posts SET body=?, version=version+1 WHERE id=? AND version=?',
                            (body, post_id, version))
        if result.rowcount != 1:
            db.rollback()
            return False
        db.executemany("INSERT INTO media_cleanup(key,state) VALUES (?, 'pending') "
                       "ON CONFLICT(key) DO NOTHING", ((key,) for key in keys))
        db.commit()
        return True
    except BaseException:
        db.rollback()
        raise
