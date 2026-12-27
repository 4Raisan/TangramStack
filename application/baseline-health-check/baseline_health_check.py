from copy import deepcopy


def baseline(adapter_id, healthy, snapshot, *, original=None):
    if not adapter_id:
        raise ValueError('Missing adapter ID')
    if original is not None and original.get('id') != adapter_id:
        raise ValueError('Restore the previous adapter before switching')
    if not healthy(adapter_id):
        raise OSError('Baseline connectivity check failed')
    current = snapshot(adapter_id)
    if current.get('id') != adapter_id:
        raise ValueError('Snapshot belongs to another adapter')
    return deepcopy(current if original is None else original)
