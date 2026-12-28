import matched_sort_timing as api

original = [3, 1, 2, 1]
seen = []

def tracked(items):
    seen.append(items.copy())
    items.sort()

ticks = iter([0, 6, 6, 9, 10, 14, 15, 20])
result = api.compare_sorts(original, {'a': tracked, 'b': tracked}, 1, 2, lambda: next(ticks))
assert result == {'a': dict(samples_ns=[6, 4], median_ns=5),
                  'b': dict(samples_ns=[3, 5], median_ns=4)}
assert seen == [[3, 1, 2, 1]] * 6 and original == [3, 1, 2, 1]
print('Passed')
