<h1><img src="assets/banner.svg" width="100%" alt="Windows Argument Quoting"></h1>

Preserve empty arguments, embedded quotes and trailing backslashes when building a native process command line.

![Arguments → Validation → CRT quoting → Command line](assets/architecture.svg)

## Use in your project

Copy [windows_arguments.py](windows_arguments.py) into your project. Pass a sequence starting with the executable path. Use only for native programs that follow Microsoft C runtime parsing. For subprocess.run pass the argument list directly. Shell interpreters have different rules.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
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
```

## Source

Adapted from [J.E.A.N. · crates/jean-process/src/cmdline.rs line 50](https://github.com/4Raisan/J.E.A.N./blob/3b34089c83e70cae16f4f1997b3d69f73fbb18b0/crates/jean-process/src/cmdline.rs#L50) by Rashen Anupama (4Raisan). Inventory T152 · [MIT license](../../LICENSE).
