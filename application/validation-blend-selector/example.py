import validation_blend_selector as api

best, table = api.select_weights([0, 1], [0.1, 0.9], [0.9, 0.1], [0, 0.5, 1])
assert [row['macro_f1'] for row in table] == [0, 1/3, 1]
assert best['weight'] == 1 and best['accuracy'] == 1
best, _ = api.select_weights([0, 1], [0, 1], [0, 1])
assert best['weight'] == 0.5
print('Passed')
