<h1><img src="assets/banner.svg" width="100%" alt="ZIP Entry Expansion Limit"></h1>

Reject a selected entry whose declared expanded size exceeds the document budget.

![ZIP metadata → Inflater → Expanded bytes → Preview](assets/architecture.svg)

## Use in your project

Copy [zip_entry_limit.mjs](zip_entry_limit.mjs) into your project. Call `readZipEntry` with the selected entry’s declared uncompressed byte count, your preview budget and a function that opens a stream of expanded chunks. Choose a streaming ZIP adapter that reports actual expanded bytes or rejects size discrepancies. The callback must avoid buffering the whole expansion. Use the archive reader to check structure, entry integrity and compressed input limits. This component returns preview bytes and performs no writes.

## Run the example

Use Node.js 20+ for the example. Run [the example](example.mjs) beside the implementation with `node example.mjs`. It prints `Passed` when the checks succeed.

```javascript
import assert from 'node:assert/strict'
import * as api from './zip_entry_limit.mjs'

import { Readable } from 'node:stream'
import { createInflateRaw, deflateRawSync } from 'node:zlib'

const content = Buffer.from('viewer preview')
const compressed = deflateRawSync(content)
const open = () => Readable.from([compressed]).pipe(createInflateRaw())
const result = await api.readZipEntry(content.length, 32, open)
assert.deepEqual(Buffer.from(result), content)
await assert.rejects(api.readZipEntry(100, 32, () => assert.fail('Opened oversized entry')), RangeError)
await assert.rejects(api.readZipEntry(4, 32, open), /beyond its declared size/)
await assert.rejects(api.readZipEntry(20, 32, open), /ended before its declared size/)
assert.deepEqual(await api.readZipEntry(0, 0, () => []), new Uint8Array())
console.log('Passed')
```

## Source

Adapted from [OmniView · app/src/viewers/zipViewer.js line 190](https://github.com/4Raisan/OmniView/blob/a0e9ffa1bd5d3e39006c443087af706be75957e4/app/src/viewers/zipViewer.js#L190) by Rashen Anupama (4Raisan). Inventory T126 · [MIT license](../../LICENSE).
