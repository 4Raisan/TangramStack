import re


def clean(rows):
    audit = dict(blank=0, invalid_target=0, conflict=0, duplicate=0)
    groups = {}
    for row in rows:
        text = row['text']
        if text is None or not text.strip():
            audit['blank'] += 1
            continue
        target = row['target']
        if type(target) is not int or target not in (0, 1):
            audit['invalid_target'] += 1
            continue
        text = ' '.join(re.sub(r'(?:https?://|www\.)\S+', ' httpurl ', text,
                               flags=re.IGNORECASE).split())
        groups.setdefault(text.casefold(), []).append({**row, 'text': text})

    kept = []
    for group in groups.values():
        if len({row['target'] for row in group}) > 1:
            audit['conflict'] += len(group)
        else:
            audit['duplicate'] += len(group) - 1
            kept.append(min(group, key=lambda row: row['id']))
    return sorted(kept, key=lambda row: row['id']), audit
