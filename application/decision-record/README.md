<h1><img src="assets/banner.svg" width="100%" alt="Decision Audit Record"></h1>

Build a structured event from a policy decision with optional task, working directory and outcome fields.

![Decision → Context → Timestamp → Audit sink](assets/architecture.svg)

## Use in your project

Copy [decision_record.py](decision_record.py) into your project. Provide stable identifiers and a short policy outcome. Omit private paths and sensitive task details. Forward the result to your own log writer for persistence and retention.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import decision_record as api

import json

row = api.record('editor', 'save', 'allow', task='draft', outcome='saved')
assert 'directory' not in row
assert json.loads(json.dumps(row))['outcome'] == 'saved'
print('Passed')
```

## Source

Adapted from [J.E.A.N. · crates/jean-policy/src/audit.rs line 79](https://github.com/4Raisan/J.E.A.N./blob/3b34089c83e70cae16f4f1997b3d69f73fbb18b0/crates/jean-policy/src/audit.rs#L79) by Rashen Anupama (4Raisan). Inventory T159 · [MIT license](../../LICENSE).
