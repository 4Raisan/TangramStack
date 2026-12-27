import floating_panel_placement as api

rect = (-1600, 20, 0, 920)
assert api.panel_position('Right edge', (300, 200), rect) == (-308, 370)
assert api.panel_position('Top middle', (300, 200), rect) == (-950, 28)
assert api.panel_position('Static', (300, 200), rect, (20, -40)) == (-300, 20)
assert api.panel_position('Left edge', (1800, 1200), rect) == (-1600, 20)
print('Passed')
