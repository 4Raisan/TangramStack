def reconcile(local, remote, default, *, complete=False):
    result = dict.fromkeys(remote, default)
    for item, group in local.items():
        if not complete or item in result:
            result[item] = group
    return result
