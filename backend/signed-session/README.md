<h1><img src="assets/banner.svg" width="100%" alt="Signed Browser Session"></h1>

Sign and verify an expiring session with Web Crypto and issue it through a cookie.

![Session ID → HMAC → Secure cookie → Verify](assets/architecture.svg)

## Use in your project

Copy [signed_session.mjs](signed_session.mjs) into your project. Use a private random 32-byte secret from the runtime. Issue after authentication, store the returned ID against the user, and send cookie as Set-Cookie over HTTPS. Look up the verified ID and check revocation on every request. Rotate the key to invalidate all tokens.

## Run the example

Use Node.js 20+ for the example. Run [the example](example.mjs) beside the implementation with `node example.mjs`. It prints `Passed` when the checks succeed.

```javascript
import assert from 'node:assert/strict'
import * as api from './signed_session.mjs'

import { randomBytes } from 'node:crypto'
const secret = randomBytes(32)
const { id, token } = await api.issue(secret, 60, 0)
assert.equal(await api.verify(token, secret, 1000), id)
assert.equal(await api.verify(token, secret, 60000), null)
assert.equal(await api.verify(token.replace('.60.', '.90.'), secret, 0), null)
console.log('Passed')
```

## Source

Adapted from [RaisanWall · src/lib/auth.ts line 43](https://github.com/4Raisan/RaisanWall/blob/d292d607f38148bc135f85bbfc92c941b4e9e57b/src/lib/auth.ts#L43) by Rashen Anupama (4Raisan). Inventory T047 · [MIT license](../../LICENSE).
