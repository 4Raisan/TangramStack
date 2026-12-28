import migration_preview as api

def normalize(row):
    if not row.get('name'):
        raise ValueError('Missing name')
    row['name'] = row['name'].strip()
    return row

rows = [{'id': 'a', 'name': ' One '}, {'id': 'b', 'name': 'Two'}, {'id': 'c'}]
assert api.preview(rows, normalize) == {
    'verified': 2, 'unchanged': 1, 'pending': ['a'], 'invalid': ['c']
}
assert rows[0]['name'] == ' One '
print('Passed')
