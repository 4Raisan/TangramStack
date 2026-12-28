def remove_node(graph, node):
    return {key: [neighbor for neighbor in neighbors if neighbor != node]
            for key, neighbors in graph.items() if key != node}
