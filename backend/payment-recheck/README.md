<h1><img src="assets/banner.svg" width="100%" alt="Payment Status Recheck"></h1>

Compare a stored order with a fresh status lookup from your payment provider.

![Order record → Provider lookup → Match details → Review result](assets/architecture.svg)

## Use in your project

Copy [payment_recheck.mjs](payment_recheck.mjs) into your project. Map trusted provider data to integer minor units and normalized currency codes. Verify webhook signatures upstream and enforce idempotency when fulfilling the order. Lookup failures propagate.

## Run the example

Use Node.js 20+ for the example. Run [the example](example.mjs) beside the implementation with `node example.mjs`. It prints `Passed` when the checks succeed.

```javascript
import assert from 'node:assert/strict'
import * as api from './payment_recheck.mjs'

const order = { id: 'a', paymentId: 'p', amount: 2500, currency: 'USD' }
const live = { ...order, orderId: 'a', status: 'settled' }
assert.equal(await api.recheck(order, () => live), 'confirmed')
assert.equal(await api.recheck(order, () => ({ ...live, amount: 25 })), 'mismatch')
console.log('Passed')
```

## Source

Adapted from [Luxora · backend/src/routes/integrations.js line 404](https://github.com/4Raisan/Luxora/blob/cc2bc5b560f98ab9c428cd495a58e2bb70310048/backend/src/routes/integrations.js#L404) by Rashen Anupama (4Raisan). Inventory T010 · [MIT license](../../LICENSE).
