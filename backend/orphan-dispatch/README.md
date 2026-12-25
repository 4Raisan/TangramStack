<h1><img src="assets/banner.svg" width="100%" alt="Orphan Cleanup Dispatcher"></h1>

Choose provider-specific cleanup and avoid listing every blob once per room.

![Provider → Metadata → Room → Cleanup](assets/architecture.svg)

## Use in your project

Copy [orphan_dispatch.mjs](orphan_dispatch.mjs) into your project. Provide either a native cleanup operation or a paginated async scan yielding room-tagged records. The fallback groups the requested rooms in memory. Recheck references and retention in the sweep callback before deletion.

## Run the example

Use Node.js 20+ for the example. Run [the example](example.mjs) beside the implementation with `node example.mjs`. It prints `Passed` when the checks succeed.

```javascript
import assert from 'node:assert/strict'
import * as api from './orphan_dispatch.mjs'

let scans = 0
const provider = {
  async *scan() { scans++; yield { room: 'a' }; yield { room: 'other' } },
  sweep: (room, rows) => [room, rows.length]
}
assert.deepEqual(await api.cleanup(provider, ['a', 'b', 'a']), [['a', 1], ['b', 0]])
assert.equal(scans, 1)
console.log('Passed')
```

## Source

Adapted from [Quick-Drop-11 · lib/storage.js line 189](https://github.com/4Raisan/Quick-Drop-11/blob/dda7dff471796a756a850a992a9cf4e12407afbd/lib/storage.js#L189) by Rashen Anupama (4Raisan). Inventory T098 · [MIT license](../../LICENSE).
