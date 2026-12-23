<h1><img src="assets/banner.svg" width="100%" alt="Stored Upload Verifier"></h1>

Verify the stored object’s key, reported type, byte count and digest before accepting it.

![Upload record → Storage read → Size and hash → Verified object](assets/architecture.svg)

## Use in your project

Copy [stored_upload.mjs](stored_upload.mjs) into your project. Provide an authenticated storage adapter returning metadata and a byte stream from the same immutable object version. Bind the upload key to its owner before calling. Verify file signatures separately.

## Run the example

Use Node.js 20+ for the example. Run [the example](example.mjs) beside the implementation with `node example.mjs`. It prints `Passed` when the checks succeed.

```javascript
import assert from 'node:assert/strict'
import * as api from './stored_upload.mjs'

import { createHash } from 'node:crypto'
const item = { key: 'a', type: 'text/plain', size: 2, sha256: createHash('sha256').update('ok').digest('hex') }
const open = () => ({ ...item, body: [Buffer.from('ok')] })
assert.equal(await api.verifyUpload(item, open, 10), true)
assert.equal(await api.verifyUpload({ ...item, sha256: 'bad' }, open, 10), false)
console.log('Passed')
```

## Source

Adapted from [Quick-Drop-11 · lib/direct-uploads.js line 34](https://github.com/4Raisan/Quick-Drop-11/blob/dda7dff471796a756a850a992a9cf4e12407afbd/lib/direct-uploads.js#L34) by Rashen Anupama (4Raisan). Inventory T095 · [MIT license](../../LICENSE).
