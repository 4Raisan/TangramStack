<h1><img src="assets/banner.svg" width="100%" alt="Short Public ID Allocator"></h1>

Probe a bounded four-digit namespace and retry storage conflicts.

![Request key → Candidate → Store → Collision](assets/architecture.svg)

## Use in your project

Copy [public_id.mjs](public_id.mjs) into your project. Use only for public lookup. Four digits are guessable. The insert callback must claim an unused ID atomically and return false only on a unique ID collision. Propagate other database errors.

## Run the example

Use Node.js 20+ for the example. Run [the example](example.mjs) beside the implementation with `node example.mjs`. It prints `Passed` when the checks succeed.

```javascript
import assert from 'node:assert/strict'
import * as api from './public_id.mjs'

const seen = new Set()
const id = await api.allocate('request', value => {
  seen.add(value)
  return seen.size === 2
})
assert.match(id, /^[0-9]{4}$/)
assert.equal(seen.size, 2)
await assert.rejects(api.allocate('request', () => false, 2), /limit/)
console.log('Passed')
```

## Source

Adapted from [Quick-Drop-11 · lib/direct-uploads.js line 22](https://github.com/4Raisan/Quick-Drop-11/blob/dda7dff471796a756a850a992a9cf4e12407afbd/lib/direct-uploads.js#L22) by Rashen Anupama (4Raisan). Inventory T094 · [MIT license](../../LICENSE).
