import single_item_inference_timer as api

calls = []
ticks = iter([0, 3, 4, 5, 6, 8])
result = api.time_prediction(calls.append, 'sample', 2, 3, lambda: next(ticks))
assert calls == [['sample']] * 5
assert result == dict(seconds=[3, 1, 2], median_seconds=2, min_seconds=1, max_seconds=3)
print('Passed')
