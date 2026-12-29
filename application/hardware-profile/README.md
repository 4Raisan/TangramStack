<h1><img src="assets/banner.svg" width="100%" alt="Hardware Profile Resolver"></h1>

Match a device model against ordered rules and fall back to a broader class when no rule matches.

![Device → Rules → Fallback → Profile](assets/architecture.svg)

## Use in your project

Copy [hardware_profile.py](hardware_profile.py) into your project. Supply ordered compiled patterns and a fallback callable for your hardware classes. The second return value identifies estimated matches. Use trusted model rules.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import hardware_profile as api

import re

rules = [(re.compile(r'^SD-'), 'solid state')]
def classify(device):
    return 'fast disk' if device.get('rpm', 0) >= 10000 else 'generic'


assert api.resolve({'product': 'SD-4'}, rules, classify) == ('solid state', 'model')
assert api.resolve({'rpm': 12000}, rules, classify) == ('fast disk', 'class')
assert api.resolve({}, rules, classify) == ('generic', 'class')
print('Passed')
```

## Source

Adapted from PLATTERIQ · `specs.py` line 557 by Rashen Anupama (4Raisan). Inventory T271 · [MIT license](../../LICENSE).
