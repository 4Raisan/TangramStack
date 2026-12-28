import svg_grid as api

from xml.etree.ElementTree import fromstring

cell = fromstring('<rect x="18" y="2" class="high"/>')
def level(rect):
    return {'high': 4}[rect.attrib['class']]

assert api.validate([cell], {(1, 0): 4}, level) == 1
try:
    api.validate([cell, cell], {(1, 0): 4}, level)
except ValueError:
    pass
else:
    raise AssertionError('Duplicate cell accepted')
print('Passed')
