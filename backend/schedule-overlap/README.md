<h1><img src="assets/banner.svg" width="100%" alt="Schedule Overlap Check"></h1>

Compare a proposed booking interval with existing work before assigning a provider.

![Booking times → Check duration → Compare windows → Conflict](assets/architecture.svg)

## Use in your project

Copy [schedule_overlap.mjs](schedule_overlap.mjs) into your project. Use one time unit and filter to the same resource and active states. Adjacent bookings can share an endpoint. Enforce the rule at write time to prevent races.

## Run the example

Use Node.js 20+ for the example. Run [the example](example.mjs) beside the implementation with `node example.mjs`. It prints `Passed` when the checks succeed.

```javascript
import assert from 'node:assert/strict'
import * as api from './schedule_overlap.mjs'

const tasks = [{ start: 10, end: 20 }]
assert.ok(api.overlaps(tasks, 5, 11))
assert.ok(!api.overlaps(tasks, 20, 25))
assert.throws(() => api.overlaps(tasks, 4, 4))
console.log('Passed')
```

## Source

Adapted from [Luxora · backend/src/services/scheduling.js line 115](https://github.com/4Raisan/Luxora/blob/cc2bc5b560f98ab9c428cd495a58e2bb70310048/backend/src/services/scheduling.js#L115) by Rashen Anupama (4Raisan). Inventory T032 · [MIT license](../../LICENSE).
