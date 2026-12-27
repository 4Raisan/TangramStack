DEFAULTS = {'status': 'status', 'task status': 'status', 'report status': 'status',
            'cancel task': 'cancel', 'stop task': 'cancel', 'cancel': 'cancel'}


def control(text, active, phrases=DEFAULTS):
    if not active:
        return None
    phrase = ' '.join(text.casefold().split()).rstrip('.!?')
    return phrases.get(phrase)
