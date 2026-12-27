import windows_arguments as api

import json
import os
import subprocess
import sys

values = ['', 'say "hello"', 'two words\\']
line = api.command_line([sys.executable, '-c', 'import sys,json;print(json.dumps(sys.argv[1:]))', *values])
assert '""' in line
if os.name == 'nt':
    assert json.loads(subprocess.check_output(line)) == values
print('Passed')
