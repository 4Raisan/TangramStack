<h1><img src="assets/banner.svg" width="100%" alt="Throttled Expiry Sweep"></h1>

Limit how often a request or timer can trigger stale booking processing.

![Trigger → Interval gate → Sweep → Result](assets/architecture.svg)

## Use in your project

Copy [expiry_sweep.mjs](expiry_sweep.mjs) into your project. Use one instance per process with a monotonic clock in milliseconds. Failed attempts also consume the interval. Use a database lease to coordinate independent servers.

## Run the example

Use Node.js 20+ for the example. Run [the example](example.mjs) beside the implementation with `node example.mjs`. It prints `Passed` when the checks succeed.

```javascript
import assert from 'node:assert/strict'
import * as api from './expiry_sweep.mjs'

let now = 0
const run = api.throttle(() => ['expired'], 50, () => now)
assert.deepEqual(await run(), ['expired'])
assert.deepEqual(await run(), [])
now = 50
assert.deepEqual(await run(), ['expired'])
console.log('Passed')
```

## Source

Adapted from [Luxora · backend/src/services/bookingTimeouts.js line 148](https://github.com/4Raisan/Luxora/blob/cc2bc5b560f98ab9c428cd495a58e2bb70310048/backend/src/services/bookingTimeouts.js#L148) by Rashen Anupama (4Raisan). Inventory T035 · [MIT license](../../LICENSE).
