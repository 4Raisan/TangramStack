import windows_filename as api

assert api.filename('CON.txt') == '_CON.txt'
assert api.filename('a:b.txt') == 'a_b.txt'
assert api.filename('long-name.png', 7) == 'lon.png'
print('Passed')
