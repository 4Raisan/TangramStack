<h1><img src="assets/banner.svg" width="100%" alt="Breadth-First Traversal"></h1>

Visit reachable neighbors once using a queue and visited set.

![Graph → Queue → Visit → Return](assets/architecture.svg)

## Use in your project

Copy [breadth_first_traversal.py](breadth_first_traversal.py) into your project. Pass a mapping from hashable keys to iterable neighbors. Lists give stable traversal in neighbor order. A missing start returns an empty list. A referenced key with no adjacency entry is visited as a leaf.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import breadth_first_traversal as api

graph = {'a': ['b', 'c'], 'b': ['a', 'd'], 'c': ['d', 'e'], 'd': ['b'], 'z': []}
assert api.breadth_first(graph, 'a') == ['a', 'b', 'c', 'd', 'e']
assert api.breadth_first(graph, 'z') == ['z']
assert api.breadth_first(graph, 'missing') == []
print('Passed')
```

## Source

Adapted from [Smart-City-Algorithms · src/Module_01/Graph.java line 80](https://github.com/4Raisan/Smart-City-Algorithms/blob/8d154f2005fe818e5937136c2f30905d4ff37766/src/Module_01/Graph.java#L80) by Rashen Anupama (4Raisan). Inventory T223 · [MIT license](../../LICENSE).
