import output_collector as api

from io import BytesIO

pipe = BytesIO(b'a' * 150000)
assert api.collect(pipe, 3, b'...') == b'aaa...'
assert pipe.tell() == 150000
assert api.collect(BytesIO(b'abc'), 3) == b'abc'
print('Passed')
