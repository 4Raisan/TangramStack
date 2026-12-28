<h1><img src="assets/banner.svg" width="100%" alt="Graph Node Removal"></h1>

Remove a location and clean up incoming adjacency references in the same operation.

![Graph → Lookup → Filter → Return](assets/architecture.svg)

## Use in your project

Copy [graph_node_removal.py](graph_node_removal.py) into your project. Pass a mapping from hashable node keys to neighbor lists. Use the returned graph for subsequent updates. Duplicate incoming edges are removed as well. Copying the adjacency lists costs linear space and time in the size of the graph.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import graph_node_removal as api

graph = {'a': ['b', 'c', 'b'], 'b': ['b', 'c'], 'c': ['a', 'b'], 'd': []}
updated = api.remove_node(graph, 'b')
assert updated == {'a': ['c'], 'c': ['a'], 'd': []}
assert graph['a'] == ['b', 'c', 'b'] and 'b' in graph
assert api.remove_node(updated, 'missing') == updated
print('Passed')
```

## Source

Adapted from [Smart-City-Algorithms · src/Module_01/Graph.java line 23](https://github.com/4Raisan/Smart-City-Algorithms/blob/8d154f2005fe818e5937136c2f30905d4ff37766/src/Module_01/Graph.java#L23) by Rashen Anupama (4Raisan). Inventory T222 · [MIT license](../../LICENSE).
