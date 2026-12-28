from collections import deque


def breadth_first(graph, start):
    if start not in graph:
        return []
    visited = {start}
    pending = deque([start])
    order = []
    while pending:
        node = pending.popleft()
        order.append(node)
        for neighbor in graph.get(node, ()):
            if neighbor not in visited:
                visited.add(neighbor)
                pending.append(neighbor)
    return order
