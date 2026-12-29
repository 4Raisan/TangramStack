import storage_category as api

types = {'sys': 'drivers', 'mp4': 'media'}
special = {'pagefile.sys': 'system'}
assert api.category('C:/pagefile.SYS', types, special) == 'system'
assert api.category('a.b.MP4', types, special) == 'media'
assert api.category('.local', types, special) == 'other'
print('Passed')
