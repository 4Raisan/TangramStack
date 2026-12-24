<h1><img src="assets/banner.svg" width="100%" alt="Revoked Session Cleanup"></h1>

Clear stale browser session data for authentication failures while preserving ordinary permission errors.

![API response → Classify denial → Browser store → Application](assets/architecture.svg)

## Use in your project

Copy [session_cleanup.mjs](session_cleanup.mjs) into your project. Use only for your authenticated API. Map server errors to explicit codes. Supply a storage adapter and a callback to reset in-memory state. An ordinary forbidden response preserves the session.

## Run the example

Use Node.js 20+ for the example. Run [the example](example.mjs) beside the implementation with `node example.mjs`. It prints `Passed` when the checks succeed.

```javascript
import assert from 'node:assert/strict'
import * as api from './session_cleanup.mjs'

const removed = []
const store = { removeItem: key => removed.push(key) }
assert.equal(api.cleanup(403, 'NO_ROLE', store, assert.fail), false)
assert.ok(api.cleanup(403, 'SESSION_REVOKED', store, () => {}))
assert.deepEqual(removed, ['token', 'user'])
console.log('Passed')
```

## Source

Adapted from [Luxora · frontend/src/services/api.js line 57](https://github.com/4Raisan/Luxora/blob/cc2bc5b560f98ab9c428cd495a58e2bb70310048/frontend/src/services/api.js#L57) by Rashen Anupama (4Raisan). Inventory T026 · [MIT license](../../LICENSE).
