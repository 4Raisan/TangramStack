<h1><img src="assets/banner.svg" width="100%" alt="Shared Request Limiter"></h1>

Limit requests by key with a bounded local map or a shared counter.

![Client key → Window counter → Quota check → HTTP decision](assets/architecture.svg)

## Use in your project

Copy [rate_limiting.mjs](rate_limiting.mjs) into your project. Pass a trusted client key. For multiple workers inject an atomic increment(key, windowMs) with expiry on first use. Local capacity exhaustion returns 503. Fixed windows allow bursts at boundaries.

## Run the example

Use Node.js 20+ for the example. Run [the example](example.mjs) beside the implementation with `node example.mjs`. It prints `Passed` when the checks succeed.

```javascript
import assert from 'node:assert/strict'
import * as api from './rate_limiting.mjs'

let now = 0
const config = { max: 1, windowMs: 100, clock: () => now }
const check = api.limiter(config)
assert.equal(await check('user'), 200)
assert.equal(await check('user'), 429)
now = 100
assert.equal(await check('user'), 200)
assert.equal(await api.limiter({ ...config, increment: async () => { throw Error() } })('user'), 503)
console.log('Passed')
```

## Source

Adapted from [Luxora · backend/src/middleware/rateLimit.js line 91](https://github.com/4Raisan/Luxora/blob/cc2bc5b560f98ab9c428cd495a58e2bb70310048/backend/src/middleware/rateLimit.js#L91) by Rashen Anupama (4Raisan). Inventory T005 · [MIT license](../../LICENSE).
