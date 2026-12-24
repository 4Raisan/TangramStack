<h1><img src="assets/banner.svg" width="100%" alt="Request Timeout Guard"></h1>

Abort a slow fetch and clear its timer.

![Request → Start timer → Await headers → Cleanup](assets/architecture.svg)

## Use in your project

Copy [request_timeout.mjs](request_timeout.mjs) into your project. Use with a fetch implementation that honors AbortSignal. The deadline covers receipt of response headers. A timed-out write can still succeed on the server, so verify state before replaying it.

## Run the example

Use Node.js 20+ for the example. Run [the example](example.mjs) beside the implementation with `node example.mjs`. It prints `Passed` when the checks succeed.

```javascript
import assert from 'node:assert/strict'
import * as api from './request_timeout.mjs'

const slow = (_, { signal }) => new Promise((resolve, reject) => {
  signal.addEventListener('abort', () => reject(signal.reason))
})
await assert.rejects(api.request('/status', {}, 5, slow), /timed out/)
assert.equal(await api.request('/status', {}, 100, () => 200), 200)
console.log('Passed')
```

## Source

Adapted from [Luxora · frontend/src/services/api.js line 23](https://github.com/4Raisan/Luxora/blob/cc2bc5b560f98ab9c428cd495a58e2bb70310048/frontend/src/services/api.js#L23) by Rashen Anupama (4Raisan). Inventory T025 · [MIT license](../../LICENSE).
