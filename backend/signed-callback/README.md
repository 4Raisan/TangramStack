<h1><img src="assets/banner.svg" width="100%" alt="Signed Payment Callback"></h1>

Validate a PayHere callback before looking up or changing the order.

![Raw request → Gateway SDK → Order lookup → Handler](assets/architecture.svg)

## Use in your project

Copy [signed_callback.mjs](signed_callback.mjs) into your project. Inject the gateway’s official verifier for the raw body and headers. It must return a verified event or null. Preserve raw bytes, check amount and currency, and make apply idempotent. The example simulates rejection.

## Run the example

Use Node.js 20+ for the example. Run [the example](example.mjs) beside the implementation with `node example.mjs`. It prints `Passed` when the checks succeed.

```javascript
import assert from 'node:assert/strict'
import * as api from './signed_callback.mjs'

let reads = 0
const handle = api.callback({ verify: () => null, lookup: () => ++reads, apply: assert.fail })
assert.equal(await handle(Buffer.from('unverified'), {}), 400)
assert.equal(reads, 0)
console.log('Passed')
```

## Source

Adapted from [Luxora · backend/src/routes/integrations.js line 107](https://github.com/4Raisan/Luxora/blob/cc2bc5b560f98ab9c428cd495a58e2bb70310048/backend/src/routes/integrations.js#L107) by Rashen Anupama (4Raisan). Inventory T007 · [MIT license](../../LICENSE).
