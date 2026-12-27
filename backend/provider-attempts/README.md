<h1><img src="assets/banner.svg" width="100%" alt="Provider Attempt List"></h1>

Build an ordered sequence of primary and fallback model targets from routing configuration.

![Route → Registry → Fallbacks → Plan](assets/architecture.svg)

## Use in your project

Copy [provider_attempts.py](provider_attempts.py) into your project. Provide named routes containing provider and model pairs. Unknown routes raise KeyError. Apply your retry policy and data-sharing rules before sending a request to another provider.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import provider_attempts as api

a, b = ('local', 'small'), ('remote', 'large')
assert api.attempts('chat', {'chat': [a, a, b]}) == [a, b]
try:
    api.attempts('unknown', {})
except KeyError:
    pass
else:
    raise AssertionError('Unknown route accepted')
print('Passed')
```

## Source

Adapted from [Cosplay · internal/proxy/routing.go line 125](https://github.com/4Raisan/Cosplay/blob/52cf7d578a805c4539406e41469fd45444169cdd/internal/proxy/routing.go#L125) by Rashen Anupama (4Raisan). Inventory T140 · [MIT license](../../LICENSE).
