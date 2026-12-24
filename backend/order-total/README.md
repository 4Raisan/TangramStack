<h1><img src="assets/banner.svg" width="100%" alt="Order Total Matcher"></h1>

Compare the reported amount and currency with the stored order before fulfillment.

![Provider amount → Minor units → Stored order → Match](assets/architecture.svg)

## Use in your project

Copy [order_total.mjs](order_total.mjs) into your project. Use an authenticated provider response. Pass the stored amount as integer minor units and set the currency precision explicitly for zero or three decimal places. Excess fractional digits fail closed.

## Run the example

Use Node.js 20+ for the example. Run [the example](example.mjs) beside the implementation with `node example.mjs`. It prints `Passed` when the checks succeed.

```javascript
import assert from 'node:assert/strict'
import * as api from './order_total.mjs'

const order = { minor: 1250, currency: 'USD' }
assert.ok(api.matches(order, '12.5', 'USD'))
assert.ok(!api.matches(order, '12.501', 'USD'))
assert.ok(!api.matches(order, '12.50', 'EUR'))
console.log('Passed')
```

## Source

Adapted from [Luxora · backend/src/routes/integrations.js line 122](https://github.com/4Raisan/Luxora/blob/cc2bc5b560f98ab9c428cd495a58e2bb70310048/backend/src/routes/integrations.js#L122) by Rashen Anupama (4Raisan). Inventory T009 · [MIT license](../../LICENSE).
