<h1><img src="assets/banner.svg" width="100%" alt="Conversation History Cache"></h1>

Retain cloned message sequences by response ID and evict the oldest entries at capacity.

![Response ID → Messages → Capacity → Lookup](assets/architecture.svg)

## Use in your project

Copy [conversation_cache.py](conversation_cache.py) into your project. Use a separate instance per user and serialize access within the host. Saving an existing response refreshes its position. Reads leave eviction order intact. Capacity counts conversations, so bound message size upstream.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import conversation_cache as api

cache = api.History(1)
cache.save('a', [{'text': 'hello'}])
cache.get('a')[0]['text'] = 'changed'
assert cache.get('a')[0]['text'] == 'hello'
cache.save('b', [])
assert cache.get('a') is None
print('Passed')
```

## Source

Adapted from [Cosplay · internal/proxy/response_store.go line 40](https://github.com/4Raisan/Cosplay/blob/52cf7d578a805c4539406e41469fd45444169cdd/internal/proxy/response_store.go#L40) by Rashen Anupama (4Raisan). Inventory T145 · [MIT license](../../LICENSE).
