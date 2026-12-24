<h1><img src="assets/banner.svg" width="100%" alt="Duplicate Settlement Guard"></h1>

Recognize repeated charge and refund notifications so the same state change is not applied twice.

![Verified event → Order status → Version guard → Outcome](assets/architecture.svg)

## Use in your project

Copy [settlement_guard.mjs](settlement_guard.mjs) into your project. Use for a single full charge and refund per order. Verify provider identity and totals first. The commit adapter must check the old status and apply side effects in one transaction. Reload on conflict.

## Run the example

Use Node.js 20+ for the example. Run [the example](example.mjs) beside the implementation with `node example.mjs`. It prints `Passed` when the checks succeed.

```javascript
import assert from 'node:assert/strict'
import * as api from './settlement_guard.mjs'

const order = { id: 7, status: 'pending' }
const save = (_, from, to) => { order.status = to; return true }
assert.equal(await api.settle(order, 'charge', save), 'applied')
assert.equal(await api.settle(order, 'refund', save), 'applied')
assert.equal(await api.settle(order, 'charge', save), 'duplicate')
console.log('Passed')
```

## Source

Adapted from [Luxora · backend/src/routes/integrations.js line 114](https://github.com/4Raisan/Luxora/blob/cc2bc5b560f98ab9c428cd495a58e2bb70310048/backend/src/routes/integrations.js#L114) by Rashen Anupama (4Raisan). Inventory T008 · [MIT license](../../LICENSE).
