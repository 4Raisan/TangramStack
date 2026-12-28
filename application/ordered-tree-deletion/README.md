<h1><img src="assets/banner.svg" width="100%" alt="Ordered Tree Deletion"></h1>

Preserve search-tree ordering when deleting a node with zero, one or two children.

![Search tree → Find → Replace → Return](assets/architecture.svg)

## Use in your project

Copy [ordered_tree_deletion.py](ordered_tree_deletion.py) into your project. Pass a binary search tree with unique comparable keys. Assign the return value to the root after each deletion. This mutates visited nodes and uses recursion proportional to tree height. A highly unbalanced tree can reach the Python recursion limit.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import ordered_tree_deletion as api

Node = api.Node
root = Node(4, Node(2, Node(1)), Node(8, Node(5, right=Node(6)), Node(9)))
root = api.delete(root, 4)
assert root == Node(5, Node(2, Node(1)), Node(8, Node(6), Node(9)))
root = api.delete(root, 2)
assert root.left == Node(1)
root = api.delete(root, 9)
assert root.right.right is None
assert api.delete(root, 99) is root
assert api.delete(Node(1), 1) is None
print('Passed')
```

## Source

Adapted from [Smart-City-Algorithms · src/Module_01/LocationBST.java line 40](https://github.com/4Raisan/Smart-City-Algorithms/blob/8d154f2005fe818e5937136c2f30905d4ff37766/src/Module_01/LocationBST.java#L40) by Rashen Anupama (4Raisan). Inventory T224 · [MIT license](../../LICENSE).
