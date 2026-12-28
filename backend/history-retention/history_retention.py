from datetime import datetime, timedelta, timezone


def prune(db, days, today=None):
    if type(days) is not int or days < 1:
        raise ValueError('Expected a positive day count')
    cutoff = (today or datetime.now(timezone.utc).date()) - timedelta(days=days - 1)
    seconds = int(datetime.combine(cutoff, datetime.min.time(), timezone.utc).timestamp())
    removed = {}
    db.execute('SAVEPOINT prune_history')
    try:
        for table in ('usage', 'usage_legacy', 'usage_minute'):
            key, value = ('minute', seconds) if table == 'usage_minute' else ('day', cutoff.isoformat())
            removed[table] = db.execute(f'DELETE FROM {table} WHERE {key} < ?', (value,)).rowcount
    except BaseException:
        db.execute('ROLLBACK TO prune_history')
        raise
    finally:
        db.execute('RELEASE prune_history')
    return removed
