from time import monotonic, sleep


def watchdog(transaction, load, restore_if_pending, timeout=90, *, clock=monotonic, wait=sleep):
    if not transaction or timeout < 0:
        raise ValueError('Invalid transaction or timeout')
    deadline = clock() + timeout
    while True:
        state = load()
        if not state or state.get('state') != 'pending' or state.get('transaction') != transaction:
            return False
        remaining = deadline - clock()
        if remaining <= 0:
            return restore_if_pending(transaction)
        wait(min(1, remaining))
