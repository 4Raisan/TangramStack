<h1><img src="assets/banner.svg" width="100%" alt="Direct Upload Client"></h1>

Hash the file in the browser, reserve an upload through the API and confirm completion after transfer.

![Browser file → API → Storage → API](assets/architecture.svg)

## Use in your project

Copy [direct_upload.mjs](direct_upload.mjs) into your project. Supply trusted reserve, transfer and confirm adapters. Reuse the request ID on retry. The server must authorize the destination and verify the uploaded bytes before marking it complete. Web Crypto needs a secure context. The whole file must fit in memory.

## Run the example

Use Node.js 20+ for the example. Run [the example](example.mjs) beside the implementation with `node example.mjs`. It prints `Passed` when the checks succeed.

```javascript
import assert from 'node:assert/strict'
import * as api from './direct_upload.mjs'

const file = new File(['abc'], 'sample.txt')
const events = []
const result = await api.upload(file, 'attempt-1', {
  reserve(meta) {
    assert.equal(meta.sha256.length, 64)
    return { id: 4 }
  },
  transfer(ticket, bytes) { events.push(bytes.byteLength) },
  confirm(id) { events.push(id); return 'saved' }
})
assert.deepEqual(events, [3, 4])
assert.equal(result, 'saved')
await assert.rejects(api.upload(file, 'large', {}, 2), RangeError)
console.log('Passed')
```

## Source

Adapted from [Quick-Drop-11 · frontend/uploads.js line 11](https://github.com/4Raisan/Quick-Drop-11/blob/dda7dff471796a756a850a992a9cf4e12407afbd/frontend/uploads.js#L11) by Rashen Anupama (4Raisan). Inventory T092 · [MIT license](../../LICENSE).
