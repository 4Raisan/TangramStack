import screen_edge_trigger as api

rect = (-1200, -20, 0, 800)
assert api.edge_triggered('Left edge', (-1200, 10), rect)
assert api.edge_triggered('Right edge', (-1, 10), rect)
assert not api.edge_triggered('Right edge', (0, 10), rect)
assert api.edge_triggered('Top middle', (-600, -17), rect)
assert not api.edge_triggered('Top middle', (-1000, -17), rect)
assert not api.edge_triggered('Top middle', (-600, -16), rect)
assert api.edge_triggered('Static', (-200, 30), rect)
print('Passed')
