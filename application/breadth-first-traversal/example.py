import breadth_first_traversal as api

graph = {'a': ['b', 'c'], 'b': ['a', 'd'], 'c': ['d', 'e'], 'd': ['b'], 'z': []}
assert api.breadth_first(graph, 'a') == ['a', 'b', 'c', 'd', 'e']
assert api.breadth_first(graph, 'z') == ['z']
assert api.breadth_first(graph, 'missing') == []
print('Passed')
