import usage_grouping as api

def identify(source):
    name = source.split('/')[0]
    return name.casefold(), name

rows = [('Editor/1', 10, 2), ('Browser/1', 7, 3),
        ('Browser/2', 5, 4), ('Other/1', 1, 0)]
apps = api.aggregate(rows, identify, minimum=10)
assert [app.label for app in apps] == ['Browser', 'Editor']
assert apps[0].total == 19
assert apps[0].sources == {'Browser/1', 'Browser/2'}
print('Passed')
