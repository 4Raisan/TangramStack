from datetime import datetime, timezone


def record(actor, operation, decision, *, task=None, directory=None, outcome=None):
    if not actor or not operation or decision not in ('allow', 'deny', 'ask'):
        raise ValueError('Missing identity or invalid decision')
    event = dict(at=datetime.now(timezone.utc).isoformat(), actor=actor,
                 operation=operation, decision=decision)
    optional = dict(task=task, directory=directory, outcome=outcome)
    event.update({key: value for key, value in optional.items() if value is not None})
    return event
