import package_index as api

index = api.PackageIndex(['Foo_bar', 'foo-bar', 'foot', 'other'])
assert index.search('FOO') == ['foo-bar', 'foot']
assert index.search('foo_', 1) == ['foo-bar']
assert not index.search('bar')
print('Passed')
