import provider_assignment as api

base = dict(available=True, skills=['repair'], areas=['east'], busy=[], workload=3)
people = [dict(base, id='a'), dict(base, id='b', busy=[(8, 10)], workload=1)]
assert api.choose(people, 'repair', 'east', 10, 11) == 'b'
assert api.choose(people, 'repair', 'east', 9, 11) == 'a'
assert api.choose(people, 'repair', 'west', 10, 11) is None
print('Passed')
