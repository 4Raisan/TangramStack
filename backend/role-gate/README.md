<h1><img src="assets/banner.svg" width="100%" alt="Role Gate"></h1>

Wrap a route with a list of allowed roles after session verification.

![Session → Role check → Access decision → Route](assets/architecture.svg)

## Use in your project

Copy [role_gate.mjs](role_gate.mjs) into your project. Mount after authentication on Express-compatible routes. Supply trusted role strings. Resource ownership requires an additional check.

## Run the example

Use Node.js 20+ for the example. Run [the example](example.mjs) beside the implementation with `node example.mjs`. It prints `Passed` when the checks succeed.

```javascript
import assert from 'node:assert/strict'
import * as api from './role_gate.mjs'

const gate = api.requireRole('editor')
const check = user => gate({ user }, { sendStatus: n => n }, () => 200)
assert.equal(check(null), 401)
assert.equal(check({ role: 'reader' }), 403)
assert.equal(check({ role: 'editor' }), 200)
console.log('Passed')
```

## Source

Adapted from [Luxora · backend/src/middleware/auth.js line 26](https://github.com/4Raisan/Luxora/blob/cc2bc5b560f98ab9c428cd495a58e2bb70310048/backend/src/middleware/auth.js#L26) by Rashen Anupama (4Raisan). Inventory T002 · [MIT license](../../LICENSE).
