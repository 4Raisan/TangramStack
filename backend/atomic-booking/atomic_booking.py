def record(db, customer, resource, token, payload):
    if not token:
        raise ValueError('A retry token is required')
    db.execute('SAVEPOINT create_booking')
    try:
        result = db.execute(
            'INSERT INTO bookings(customer,resource,payload) VALUES(?,?,?)',
            (customer, resource, payload)
        ).lastrowid
        db.execute('INSERT INTO retries(customer,resource,token,payload,result) VALUES(?,?,?,?,?)',
                   (customer, resource, token, payload, result))
    except BaseException:
        db.execute('ROLLBACK TO create_booking')
        raise
    finally:
        db.execute('RELEASE create_booking')
    return result
