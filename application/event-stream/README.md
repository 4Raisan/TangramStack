<h1><img src="assets/banner.svg" width="100%" alt="Event Stream Subscription"></h1>

Open an EventSource, route named events to handlers and close the stream on cleanup.

![Browser → Event names → Reconnect → Dispose](assets/architecture.svg)

## Use in your project

Copy [event_stream.mjs](event_stream.mjs) into your project. Use a same-origin stream with cookie authentication. Handlers receive MessageEvent objects. Return the disposer from your UI lifecycle hook. The browser controls retry timing.

## Run the example

Use Node.js 20+ for the example. Run [the example](example.mjs) beside the implementation with `node example.mjs`. It prints `Passed` when the checks succeed.

```javascript
import assert from 'node:assert/strict'
import * as api from './event_stream.mjs'

let source, count = 0
class TestStream extends EventTarget {
  constructor() { super(); source = this }
  close() { this.closed = true }
}
const stop = api.subscribe('/events', { task: () => count++ }, () => count++, TestStream)
for (const name of ['open', 'task', 'open']) source.dispatchEvent(new Event(name))
stop()
source.dispatchEvent(new Event('task'))
assert.equal(count, 2)
assert.ok(source.closed)
console.log('Passed')
```

## Source

Adapted from [Luxora · frontend/src/hooks/useRealtime.js line 37](https://github.com/4Raisan/Luxora/blob/cc2bc5b560f98ab9c428cd495a58e2bb70310048/frontend/src/hooks/useRealtime.js#L37) by Rashen Anupama (4Raisan). Inventory T029 · [MIT license](../../LICENSE).
