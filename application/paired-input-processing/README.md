<h1><img src="assets/banner.svg" width="100%" alt="Paired Input Processing"></h1>

Parse two integer lists and apply a function pairwise.

![Input → Parse → Validate → Apply](assets/architecture.svg)

## Use in your project

Copy [paired_input_processing.py](paired_input_processing.py) into your project. Pass two whitespace-delimited strings and the pairwise operation. Both lists are parsed and checked before the callback runs. Integer conversion and callback exceptions propagate. Two blank lists return an empty result.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import paired_input_processing as api

from operator import mul
from unittest.mock import Mock

assert api.process_pairs('2   -4', '3\t5', mul) == [6, -20]
assert api.process_pairs('', '  ', mul) == []
operation = Mock()
for first, second in [('1 2', '3'), ('1 x', '2 3')]:
    try:
        api.process_pairs(first, second, operation)
    except ValueError:
        pass
    else:
        raise AssertionError('Invalid input should fail before applying operation')
operation.assert_not_called()
print('Passed')
```

## Source

Adapted from [py-Tricks · map( {dtype} , ... ).py line 45](https://github.com/4Raisan/py-Tricks/blob/298fb53fee6c6a4fdb8ca9362512b5b560f9b224/map%28%20%7Bdtype%7D%20%2C%20...%20%29.py#L45) by Rashen Anupama (4Raisan). Inventory T234 · [MIT license](../../LICENSE).
