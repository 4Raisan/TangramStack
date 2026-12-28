import label_conflict_cleaner as api

rows = [dict(id=i, text=text, target=target) for i, text, target in [
    (7, 'LOOK https://one.test', 1), (1, 'Look  www.two.test', 1),
    (3, 'Fire', 0), (4, 'fire', 1), (5, '  ', 0), (6, 'ok', 4),
]]
kept, audit = api.clean(rows)
assert kept == [dict(id=1, text='Look httpurl', target=1)]
assert audit == dict(blank=1, invalid_target=1, conflict=2, duplicate=1)
assert sum(audit.values()) + len(kept) == len(rows)
assert rows[1]['text'] == 'Look  www.two.test'
print('Passed')
