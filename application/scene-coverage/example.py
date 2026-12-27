import scene_coverage as api

scenes = [{'id': 'intro', 'refs': ['a']}]
assert api.issues(scenes, ['a']) == []
scenes.append({'id': 'intro', 'refs': ['c']})
assert api.issues(scenes, ['a', 'b']) == [('invalid-id', 1), ('unknown', 'c'), ('missing', 'b')]
print('Passed')
