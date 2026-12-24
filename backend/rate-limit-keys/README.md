<h1><img src="assets/banner.svg" width="100%" alt="Rate Limit Keys"></h1>

Turn multiple request identities into counter keys without storing raw identifiers in each key.

![Request → Normalize → Keyed digest → Counters](assets/architecture.svg)

## Use in your project

Copy [rate_limit_keys.mjs](rate_limit_keys.mjs) into your project. Use the address resolved by your configured proxy policy. Share a random secret of at least 32 bytes across instances. Rotating it starts new counters. Apply each key independently.

## Run the example

Use Node.js 20+ for the example. Run [the example](example.mjs) beside the implementation with `node example.mjs`. It prints `Passed` when the checks succeed.

```javascript
import assert from 'node:assert/strict'
import * as api from './rate_limit_keys.mjs'

const secret = Buffer.alloc(32, 1)
const keys = api.keys(secret, '::ffff:192.0.2.1', 42)
assert.equal(keys[0], api.keys(secret, '192.0.2.1')[0])
assert.equal(keys.length, 2)
assert.ok(!keys[0].includes('192.0.2.1'))
console.log('Passed')
```

## Source

Adapted from [Luxora · backend/src/middleware/rateLimit.js line 80](https://github.com/4Raisan/Luxora/blob/cc2bc5b560f98ab9c428cd495a58e2bb70310048/backend/src/middleware/rateLimit.js#L80) by Rashen Anupama (4Raisan). Inventory T006 · [MIT license](../../LICENSE).
