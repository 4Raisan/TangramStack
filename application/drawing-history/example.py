import drawing_history as api

h = api.History([], limit=1)
h.commit([1])
h.commit([1, 2])
assert h.step() == h.step() == [1]
assert h.step(redo=True) == [1, 2]
h.step()
h.commit([3])
assert h.step(redo=True) == [3]
print('Passed')
