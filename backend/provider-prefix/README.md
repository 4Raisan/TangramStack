<h1><img src="assets/banner.svg" width="100%" alt="AI Provider Prefix Router"></h1>

Resolve a model prefix to an enabled provider by ID or display name.

![Request → Registry → Alias → Target](assets/architecture.svg)

## Use in your project

Copy [provider_prefix.py](provider_prefix.py) into your project. Pass a trusted registry keyed by provider ID. Exact IDs take precedence over display names. Ambiguous names and disabled providers fail closed. Apply model-level authorization before invoking the selected provider.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import provider_prefix as api

registry = {'p1': dict(name='Local', enabled=True), 'p2': dict(name='Alt', enabled=False)}
assert api.route('local:small:v2', registry) == ('p1', 'small:v2')
assert api.route('p1:model', registry) == ('p1', 'model')
try:
    api.route('p2:model', registry)
except ValueError:
    pass
else:
    raise AssertionError('Disabled provider selected')
print('Passed')
```

## Source

Adapted from [Cosplay · internal/proxy/routing.go line 158](https://github.com/4Raisan/Cosplay/blob/52cf7d578a805c4539406e41469fd45444169cdd/internal/proxy/routing.go#L158) by Rashen Anupama (4Raisan). Inventory T262 · [MIT license](../../LICENSE).
