<h1><img src="assets/banner.svg" width="100%" alt="Verification Link Issuer"></h1>

Generate a token, persist its hash and expiry, and pass the link to a mail adapter.

![Account → Random token → Record → Mail adapter](assets/architecture.svg)

## Use in your project

Copy [verification_link.mjs](verification_link.mjs) into your project. Use a fixed trusted HTTPS page and inject storage and delivery functions. Invalidate older records on reissue. Delivery failures propagate and the stored record expires after the configured lifetime.

## Run the example

Use Node.js 20+ for the example. Run [the example](example.mjs) beside the implementation with `node example.mjs`. It prints `Passed` when the checks succeed.

```javascript
import assert from 'node:assert/strict'
import * as api from './verification_link.mjs'

let record, link
await api.issue({ page: 'https://example.org/verify', userId: 1, email: 'a@example.org',
  save: row => { record = row }, send: (_, url) => { link = url } })
const token = new URL(link).searchParams.get('token')
assert.equal(token.length, 64)
assert.notEqual(record.digest, token)
console.log('Passed')
```

## Source

Adapted from [Luxora · backend/src/routes/auth.js line 138](https://github.com/4Raisan/Luxora/blob/cc2bc5b560f98ab9c428cd495a58e2bb70310048/backend/src/routes/auth.js#L138) by Rashen Anupama (4Raisan). Inventory T004 · [MIT license](../../LICENSE).
