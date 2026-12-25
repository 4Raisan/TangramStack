<h1><img src="assets/banner.svg" width="100%" alt="Upload Retry Matcher"></h1>

Return the previous reservation for a matching request ID and reject different content under the same ID.

![Request → Reservation → Payload → Decision](assets/architecture.svg)

## Use in your project

Copy [upload_retry.mjs](upload_retry.mjs) into your project. Pass validated file metadata and records belonging to one authenticated account. A null result means the ID is new. Enforce uniqueness in storage to handle concurrent reservations.

## Run the example

Use Node.js 20+ for the example. Run [the example](example.mjs) beside the implementation with `node example.mjs`. It prints `Passed` when the checks succeed.

```javascript
import assert from 'node:assert/strict'
import * as api from './upload_retry.mjs'

const item = { requestId: 'abc', file: { name: 'a', type: 'text/plain', size: 1, sha256: 'a'.repeat(64) } }
assert.equal(api.retry([item], structuredClone(item)), item)
assert.equal(api.retry([], item), null)
assert.throws(() => api.retry([item], { ...item, text: 'other' }), { status: 409 })
console.log('Passed')
```

## Source

Adapted from [Quick-Drop-11 · lib/direct-uploads.js line 17](https://github.com/4Raisan/Quick-Drop-11/blob/dda7dff471796a756a850a992a9cf4e12407afbd/lib/direct-uploads.js#L17) by Rashen Anupama (4Raisan). Inventory T093 · [MIT license](../../LICENSE).
