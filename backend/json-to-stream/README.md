<h1><img src="assets/banner.svg" width="100%" alt="JSON to Stream Adapter"></h1>

Wrap a completed chat response in streaming event format for callers that expect SSE.

![Chat response → Choices → SSE → Client](assets/architecture.svg)

## Use in your project

Copy [json_to_stream.py](json_to_stream.py) into your project. Write the returned UTF-8 text as text/event-stream. This adapts a completed chat response into one chunk and an end marker. It cannot reduce the time spent waiting for the original reply.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import json_to_stream as api

import json

reply = {'choices': [{'message': {'content': 'one\ntwo'}}]}
text = api.stream(reply)
assert text.endswith('data: [DONE]\n\n')
assert json.loads(text.splitlines()[0][6:])['choices'][0]['delta'] == {'content': 'one\ntwo'}
print('Passed')
```

## Source

Adapted from [Cosplay · internal/proxy/upstream.go line 203](https://github.com/4Raisan/Cosplay/blob/52cf7d578a805c4539406e41469fd45444169cdd/internal/proxy/upstream.go#L203) by Rashen Anupama (4Raisan). Inventory T147 · [MIT license](../../LICENSE).
