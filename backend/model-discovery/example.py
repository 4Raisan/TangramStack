import model_discovery as api

def fetch(url):
    assert url == '/models'
    return {'models': [{'name': name} for name in ['a', 'a', 'b']]}

assert api.discover(fetch, '/models', 'models', 'name') == ['a', 'b']
print('Passed')
