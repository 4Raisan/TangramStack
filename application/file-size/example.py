import file_size as api

assert api.display_size(None) == 'Unknown'
assert api.display_size(0) == '0 B'
assert api.display_size(1536) == '1.5 KiB'
assert api.display_size(1024**2 - 1) == '1.0 MiB'
assert api.display_size(1024**4, 2) == '1.00 TiB'
print('Passed')
