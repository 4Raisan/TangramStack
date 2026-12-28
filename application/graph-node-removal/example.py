import graph_node_removal as api

graph = {'a': ['b', 'c', 'b'], 'b': ['b', 'c'], 'c': ['a', 'b'], 'd': []}
updated = api.remove_node(graph, 'b')
assert updated == {'a': ['c'], 'c': ['a'], 'd': []}
assert graph['a'] == ['b', 'c', 'b'] and 'b' in graph
assert api.remove_node(updated, 'missing') == updated
print('Passed')
