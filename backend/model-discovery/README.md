<h1><img src="assets/banner.svg" width="100%" alt="Model Discovery Adapter"></h1>

Fetch available model IDs using the configured provider’s listing format.

![Provider → Transport → Schema → Catalog](assets/architecture.svg)

## Use in your project

Copy [model_discovery.py](model_discovery.py) into your project. Inject a fetch function that handles authorization, timeout and provider pagination. Select the collection and ID keys for the response schema. Listed models may still require separate inference permissions.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import model_discovery as api

def fetch(url):
    assert url == '/models'
    return {'models': [{'name': name} for name in ['a', 'a', 'b']]}

assert api.discover(fetch, '/models', 'models', 'name') == ['a', 'b']
print('Passed')
```

## Source

Adapted from [Cosplay · internal/providers/discover.go line 50](https://github.com/4Raisan/Cosplay/blob/52cf7d578a805c4539406e41469fd45444169cdd/internal/providers/discover.go#L50) by Rashen Anupama (4Raisan). Inventory T142 · [MIT license](../../LICENSE).
