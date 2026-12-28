from copy import deepcopy


def preview(rows, transform):
    seen = set()
    report = {'verified': 0, 'unchanged': 0, 'pending': [], 'invalid': []}
    for row in rows:
        key = row['id']
        if not isinstance(key, str) or not key or key in seen:
            raise ValueError('Expected a unique string ID')
        seen.add(key)
        try:
            candidate = transform(deepcopy(row))
            if not isinstance(candidate, dict) or candidate.get('id') != key:
                raise ValueError('Invalid transformed record')
        except ValueError:
            report['invalid'].append(key)
            continue
        report['verified'] += 1
        if candidate == row:
            report['unchanged'] += 1
        else:
            report['pending'].append(key)
    return report
