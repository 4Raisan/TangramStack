<h1><img src="assets/banner.svg" width="100%" alt="Expiring Record Reader"></h1>

Cap each record’s lifetime, remove expired entries and return the remainder newest first.

![Storage → Lifetime → Expired → Active](assets/architecture.svg)

## Use in your project

Copy [active_records.mjs](active_records.mjs) into your project. Pass milliseconds for all timestamps and the maximum lifetime. Implement removeIfCurrent as an atomic version comparison to protect newer writes. An invalid batch fails before cleanup begins.

## Run the example

Use Node.js 20+ for the example. Run [the example](example.mjs) beside the implementation with `node example.mjs`. It prints `Passed` when the checks succeed.

```javascript
import assert from 'node:assert/strict'
import * as api from './active_records.mjs'

const removed = []
const store = {
  list: () => [0, 4, 7].map(t => ({ id: String(t), createdAt: t, version: 1, expiresAt: 90 })),
  removeIfCurrent: (id, version) => removed.push([id, version])
}
assert.deepEqual((await api.active(store, 10, 10)).map(r => r.id), ['7', '4'])
assert.deepEqual(removed, [['0', 1]])
console.log('Passed')
```

## Source

Adapted from [Quick-Drop-11 · lib/storage.js line 178](https://github.com/4Raisan/Quick-Drop-11/blob/dda7dff471796a756a850a992a9cf4e12407afbd/lib/storage.js#L178) by Rashen Anupama (4Raisan). Inventory T097 · [MIT license](../../LICENSE).
