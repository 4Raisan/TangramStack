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
