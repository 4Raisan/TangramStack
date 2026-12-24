<h1><img src="assets/banner.svg" width="100%" alt="Subscription Allowance"></h1>

Resolve the limits and usage attached to an active subscription before granting a benefit.

![Account → Usage lookup → Group quotas → Snapshot](assets/architecture.svg)

## Use in your project

Copy [allowance_snapshot.mjs](allowance_snapshot.mjs) into your project. Inject loaders scoped to the same account and billing period. This adapter adds active allowances by category. Reserve usage in a database transaction before granting anything.

## Run the example

Use Node.js 20+ for the example. Run [the example](example.mjs) beside the implementation with `node example.mjs`. It prints `Passed` when the checks succeed.

```javascript
import assert from 'node:assert/strict'
import * as api from './allowance_snapshot.mjs'

const plans = () => [{ category: 'jobs', limit: 5 }, { category: 'jobs', limit: 3 }]
const used = () => new Map([['jobs', 6]])
assert.equal((await api.snapshot(7, plans, used))[0].remaining, 2)
console.log('Passed')
```

## Source

Adapted from [Luxora · backend/src/services/entitlements.js line 36](https://github.com/4Raisan/Luxora/blob/cc2bc5b560f98ab9c428cd495a58e2bb70310048/backend/src/services/entitlements.js#L36) by Rashen Anupama (4Raisan). Inventory T034 · [MIT license](../../LICENSE).
