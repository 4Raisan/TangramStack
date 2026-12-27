<h1><img src="assets/banner.svg" width="100%" alt="Provider Base URL"></h1>

Clean a configured endpoint before deriving model-list and chat URLs.

![Endpoint → Validation → Suffix → Base](assets/architecture.svg)

## Use in your project

Copy [provider_base_url.py](provider_base_url.py) into your project. Use trusted configuration. Supply provider-specific endpoint suffixes, longest first. Query parameters and embedded credentials are rejected. Restrict HTTP to trusted local services in your application.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import provider_base_url as api

assert api.base_url(' https://example.org/v1/chat/completions/ ') == 'https://example.org/v1'
assert api.base_url('http://localhost:8000/v2/messages', ['/messages']) == 'http://localhost:8000/v2'
print('Passed')
```

## Source

Adapted from [Cosplay · internal/providers/normalize.go line 12](https://github.com/4Raisan/Cosplay/blob/52cf7d578a805c4539406e41469fd45444169cdd/internal/providers/normalize.go#L12) by Rashen Anupama (4Raisan). Inventory T141 · [MIT license](../../LICENSE).
