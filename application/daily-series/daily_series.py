from datetime import date, timedelta


def validate(rows):
    previous = None
    count = 0
    for row in rows:
        current = date.fromisoformat(row['date'])
        if previous and current != previous + timedelta(days=1):
            raise ValueError('Repeated, missing or out-of-order day')
        if type(row['weekday']) is not int or row['weekday'] != (current.weekday() + 1) % 7:
            raise ValueError('Weekday mismatch')
        if type(row['count']) is not int or row['count'] < 0:
            raise ValueError('Invalid daily count')
        previous = current
        count += 1
    if not count:
        raise ValueError('Empty calendar')
    return count
