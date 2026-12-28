import stratified_split as api

labels = ['wet'] * 12 + ['dry'] * 8
train, val, test = api.split_indices(labels, (10, 5, 5), seed=7)
assert (train, val, test) == api.split_indices(labels, (10, 5, 5), seed=7)
assert sorted(train + val + test) == list(range(20))
assert [(len(part), sum(labels[i] == 'wet' for i in part))
        for part in (train, val, test)] == [(10, 6), (5, 3), (5, 3)]
assert api.split_indices([], (0, 0, 0)) == ([], [], [])
print('Passed')
