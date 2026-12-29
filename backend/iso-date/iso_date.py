import re
from datetime import date, datetime


def parse(value):
    day = r'[0-9]{4}-[0-9]{2}-[0-9]{2}'
    clock = r'T[0-9]{2}:[0-9]{2}:[0-9]{2}(?:\.[0-9]{1,3})?'
    zone = r'(?:Z|[+-](?:[01][0-9]|2[0-3]):[0-5][0-9])'
    if re.fullmatch(day, value):
        return date.fromisoformat(value)
    if not re.fullmatch(day + clock + zone, value):
        raise ValueError('Invalid date or timestamp')
    return datetime.fromisoformat(value.replace('Z', '+00:00'))
