<h1><img src="assets/banner.svg" width="100%" alt="Bearer Middleware Adapter"></h1>

Read an authorization token, attach the verified user to the request and map verification failures to HTTP responses.

![Request → Bearer → Session → Handler](assets/architecture.svg)

## Use in your project

Copy [bearer_middleware.mjs](bearer_middleware.mjs) into your project. Mount on a protected Express-style route over HTTPS. Inject a session verifier that checks validity and revocation and returns a user object. Signal rejection with null or statusCode 401 or 403. Other verifier failures produce a generic 503. Apply resource permissions separately.

## Run the example

Use Node.js 20+ for the example. Run [the example](example.mjs) beside the implementation with `node example.mjs`. It prints `Passed` when the checks succeed.

```javascript
import assert from 'node:assert/strict'
import * as api from './bearer_middleware.mjs'

const res = { setHeader() {}, status(code) { return { json: () => code } } }
const next = () => 200
const auth = api.bearer(async value => value === 'sample' ? { id: 7 } : null)
const req = { headers: { authorization: 'Bearer sample' } }
assert.equal(await auth(req, res, next), 200)
assert.equal(req.user.id, 7)
assert.equal(await auth({ headers: {} }, res, next), 401)
assert.equal(await auth({ headers: { authorization: 'Bearer invalid' } }, res, next), 401)
const offline = api.bearer(async () => { throw new Error('offline') })
assert.equal(await offline(req, res, next), 503)
console.log('Passed')
```

## Source

Adapted from [Luxora · backend/src/middleware/auth.js line 13](https://github.com/4Raisan/Luxora/blob/cc2bc5b560f98ab9c428cd495a58e2bb70310048/backend/src/middleware/auth.js#L13) by Rashen Anupama (4Raisan). Inventory T250 · [MIT license](../../LICENSE).
