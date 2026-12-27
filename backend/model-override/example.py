import model_override as api

settings = {'summary': 'small', 'review': ' '}
assert api.model_for('summary', settings, 'large') == 'small'
assert api.model_for('review', settings, 'large') == 'large'
assert api.model_for('other', settings, 'large') == 'large'
print('Passed')
