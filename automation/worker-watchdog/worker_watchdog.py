def verdict(*, running, cancelled, now, deadline, heartbeat, idle=0):
    if not running:
        return 'done'
    if cancelled:
        return 'cancelled'
    if now >= deadline:
        return 'deadline'
    if idle > 0 and now - heartbeat >= idle:
        return 'idle'
    return 'continue'
