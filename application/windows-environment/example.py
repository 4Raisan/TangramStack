import windows_environment as api

block = api.encode({'Z': 'a=b', 'app': 'café'})
assert block.decode('utf-16-le') == 'app=café\0Z=a=b\0\0'
assert api.encode({}) == bytes(4)
print('Passed')
