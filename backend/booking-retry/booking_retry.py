import json


def canonical(payload):
    return json.dumps(payload, sort_keys=True, separators=(',', ':'), allow_nan=False)


def lookup(db, customer, resource, key, payload):
    if not key:
        return None
    row = db.execute('''
        SELECT payload, result FROM retries
        WHERE customer=? AND resource=? AND token=?
    ''', (customer, resource, key)).fetchone()
    if row is None:
        return None
    if row[0] != canonical(payload):
        raise ValueError("Retry key already used for a different request")
    return row[1]
