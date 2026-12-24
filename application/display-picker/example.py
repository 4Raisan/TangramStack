import display_picker as api

items = api.picker([(7, 'Editor')], [('A', 1920, 1080, True), ('B', 900, 1600, False)])
assert items['window', 7] == 'Editor'
assert items['display', 'A'].endswith('(primary)')
assert items['display', 'B'] == 'B · 900 × 1600'
print('Passed')
