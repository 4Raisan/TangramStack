import conversation_cache as api

cache = api.History(1)
cache.save('a', [{'text': 'hello'}])
cache.get('a')[0]['text'] = 'changed'
assert cache.get('a')[0]['text'] == 'hello'
cache.save('b', [])
assert cache.get('a') is None
print('Passed')
