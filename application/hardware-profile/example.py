import hardware_profile as api

import re

rules = [(re.compile(r'^SD-'), 'solid state')]
def classify(device):
    return 'fast disk' if device.get('rpm', 0) >= 10000 else 'generic'


assert api.resolve({'product': 'SD-4'}, rules, classify) == ('solid state', 'model')
assert api.resolve({'rpm': 12000}, rules, classify) == ('fast disk', 'class')
assert api.resolve({}, rules, classify) == ('generic', 'class')
print('Passed')
