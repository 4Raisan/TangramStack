import fuzzy_search as api

names = ['Requests', 'requests', 'NumPy', 'pytest']
assert api.search('reqeusts', names) == ['Requests']
assert api.search('numpy', names, 1) == ['NumPy']
assert api.search('py', names) == ['NumPy', 'pytest']
assert api.search('', names) == []
print('Passed')
