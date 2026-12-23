<h1><img src="assets/banner.svg" width="100%" alt="Bounded API Cache"></h1>

Cache asynchronous lookups with expiry, explicit refresh and a fixed capacity.

![Request key → Expiry check → Load on miss → Cached response](assets/architecture.svg)

## Use in your project

Copy [bounded_cache.mjs](bounded_cache.mjs) into your project. Use a separate cache per authorization scope. Keys must include all response parameters. Entries expire after a fixed TTL and the oldest insertion leaves at capacity. Concurrent misses can issue duplicate requests.

## Run the example

Use Node.js 20+ for the example. Run [the example](example.mjs) beside the implementation with `node example.mjs`. It prints `Passed` when the checks succeed.

```javascript
import assert from 'node:assert/strict'
import * as api from './bounded_cache.mjs'

let calls = 0
const read = api.cache(() => ++calls, { capacity: 1, clock: () => 0 })
assert.equal(await read('a'), await read('a'))
assert.equal(await read('a', true), 2)
await read('b')
assert.equal(await read('a'), 4)
console.log('Passed')
```

## Source

Adapted from [YakKeeper · src/lib/hub-github.ts line 4](https://github.com/4Raisan/YakKeeper/blob/50ea8b10362fb04a5246a28b185ae5d3eb791352/src/lib/hub-github.ts#L4) by Rashen Anupama (4Raisan). Inventory T103 · [MIT license](../../LICENSE).
