<h1><img src="assets/banner.svg" width="100%" alt="Public Storage Errors"></h1>

Convert a provider outage or suspension into a retry message without exposing raw service errors.

![Provider → Classify → Public message → Client](assets/architecture.svg)

## Use in your project

Copy [storage_errors.mjs](storage_errors.mjs) into your project. Call only for storage availability failures. Return the fixed fields to the client and keep diagnostic details in protected logs. Use the provider’s documented error code when available.

## Run the example

Use Node.js 20+ for the example. Run [the example](example.mjs) beside the implementation with `node example.mjs`. It prints `Passed` when the checks succeed.

```javascript
import assert from 'node:assert/strict'
import * as api from './storage_errors.mjs'

const result = api.publicError(new Error('Store has been suspended for account abc'))
assert.equal(result.code, 'STORAGE_SUSPENDED')
assert.ok(!JSON.stringify(result).includes('abc'))
assert.equal(api.publicError(null).status, 503)
console.log('Passed')
```

## Source

Adapted from [Quick-Drop-11 · lib/storage-error.js line 1](https://github.com/4Raisan/Quick-Drop-11/blob/dda7dff471796a756a850a992a9cf4e12407afbd/lib/storage-error.js#L1) by Rashen Anupama (4Raisan). Inventory T099 · [MIT license](../../LICENSE).
