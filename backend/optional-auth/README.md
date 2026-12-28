<h1><img src="assets/banner.svg" width="100%" alt="Optional Authentication"></h1>

Permit anonymous requests without credentials while validating any supplied authorization header.

![Incoming request → Absent → Present → Route](assets/architecture.svg)

## Use in your project

Copy [optional_auth.mjs](optional_auth.mjs) into your project. Mount before a route that supports anonymous use. Inject your existing required-auth middleware. It must reject malformed or expired credentials. The adapter sends every supplied header through that verifier, including empty strings.

## Run the example

Use Node.js 20+ for the example. Run [the example](example.mjs) beside the implementation with `node example.mjs`. It prints `Passed` when the checks succeed.

```javascript
import assert from 'node:assert/strict'
import * as api from './optional_auth.mjs'

const middleware = api.optionalAuth((req, res) => res.status(401))
const response = { status: code => code }
const next = () => 'anonymous'
assert.equal(middleware({ headers: {} }, response, next), 'anonymous')
for (const authorization of ['', 'invalid']) {
  assert.equal(middleware({ headers: { authorization } }, response, next), 401)
}
console.log('Passed')
```

## Source

Adapted from [Luxora · backend/src/middleware/auth.js line 21](https://github.com/4Raisan/Luxora/blob/cc2bc5b560f98ab9c428cd495a58e2bb70310048/backend/src/middleware/auth.js#L21) by Rashen Anupama (4Raisan). Inventory T242 · [MIT license](../../LICENSE).
