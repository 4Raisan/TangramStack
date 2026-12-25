import scroll_selection as api

assert api.reveal(6, 10, 20, 80, 0) == 60
assert api.reveal(2, 10, 20, 80, 60) == 40
assert api.reveal(3, 10, 20, 80, 40) == 40
assert api.reveal(-1, 0, 20, 80, 200) == 0
print('Passed')
