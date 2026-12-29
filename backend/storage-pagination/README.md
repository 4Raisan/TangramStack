<h1><img src="assets/banner.svg" width="100%" alt="Cursor-Based Storage Pagination"></h1>

Iterate through object storage pages and detect invalid continuation cursors.

![Prefix → Page → Cursor → Continue](assets/architecture.svg)

## Use in your project

Copy [storage_pagination.mjs](storage_pagination.mjs) into your project. Pass an async list function returning blobs, hasMore and cursor. Set the page budget for your workload. Consumers can stop early. A late failure may follow already yielded rows, so use idempotent processing for retries.

## Run the example

Use Node.js 20+ for the example. Run [the example](example.mjs) beside the implementation with `node example.mjs`. It prints `Passed` when the checks succeed.

```javascript
import assert from 'node:assert/strict'
import * as api from './storage_pagination.mjs'

const page = ({ cursor }) => cursor
  ? { blobs: ['b'], hasMore: false }
  : { blobs: ['a'], hasMore: true, cursor: 'next' }
const items = []
for await (const item of api.objects(page, 'folder/')) items.push(item)
assert.deepEqual(items, ['a', 'b'])
const stalled = api.objects(() => ({ blobs: [], hasMore: true, cursor: 'same' }), '')
await assert.rejects(stalled.next(), /repeated/)
console.log('Passed')
```

## Source

Adapted from [Quick-Drop-11 · lib/storage.js line 86](https://github.com/4Raisan/Quick-Drop-11/blob/dda7dff471796a756a850a992a9cf4e12407afbd/lib/storage.js#L86) by Rashen Anupama (4Raisan). Inventory T259 · [MIT license](../../LICENSE).
