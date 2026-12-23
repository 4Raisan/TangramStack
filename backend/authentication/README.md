<h1><img src="assets/banner.svg" width="100%" alt="Live Session Verifier"></h1>

Verify the token, reload the account and reject inactive users or an old token version.

![Token → Verify claims → Reload account → Active session](assets/architecture.svg)

## Use in your project

Copy [authentication.mjs](authentication.mjs) into your project. Supply a verifier that checks signature, audience, issuer and expiry. Map the returned account to your public fields. Store failures propagate so the caller can retry.

## Run the example

Use Node.js 20+ for the example. Run [the example](example.mjs) beside the implementation with `node example.mjs`. It prints `Passed` when the checks succeed.

```javascript
import assert from 'node:assert/strict'
import * as api from './authentication.mjs'

const verify = () => ({ id: 7, tokenVersion: 3 })
const lookup = id => ({ id, active: true, tokenVersion: 3 })
assert.equal((await api.verifySession('sample', verify, lookup)).id, 7)
await assert.rejects(api.verifySession('sample', verify, id => ({ ...lookup(id), tokenVersion: 4 })), /Revoked/)
console.log('Passed')
```

## Source

Adapted from [Luxora · backend/src/services/sessionAuth.js line 2](https://github.com/4Raisan/Luxora/blob/cc2bc5b560f98ab9c428cd495a58e2bb70310048/backend/src/services/sessionAuth.js#L2) by Rashen Anupama (4Raisan). Inventory T001 · [MIT license](../../LICENSE).
