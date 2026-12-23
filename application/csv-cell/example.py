import csv_cell as api

import csv
from io import StringIO

out = StringIO()
csv.writer(out).writerow([api.cell('\t=1+1'), api.cell('a,b'), 3])
assert next(csv.reader(StringIO(out.getvalue()))) == ["'\t=1+1", 'a,b', '3']
assert api.cell('normal') == 'normal'
print('Passed')
