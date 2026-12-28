import usage_csv as api

import csv
from io import StringIO

output = StringIO()
def query(start, end, group):
    assert (start, end, group) == (0, 10, 'network')
    return [(' =1+1', 10, 20), ('a,b', 2, 4)]

assert api.write_usage(output, query, 0, 10, 'network') == 2
output.seek(0)
assert list(csv.reader(output))[1:] == [["' =1+1", '10', '20'], ['a,b', '2', '4']]
print('Passed')
