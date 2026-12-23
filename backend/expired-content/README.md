<h1><img src="assets/banner.svg" width="100%" alt="Expired Content Archiver"></h1>

Archive expired rows after a configurable grace period, defaulting to 72 hours.

![Published rows → Grace period → Version match → Archive count](assets/architecture.svg)

## Use in your project

Copy [expired_content.mjs](expired_content.mjs) into your project. Map timestamps to epoch milliseconds. Implement archiveIfCurrent as one conditional database update matching ID, status and version. A concurrent edit must return false.

## Run the example

Use Node.js 20+ for the example. Run [the example](example.mjs) beside the implementation with `node example.mjs`. It prints `Passed` when the checks succeed.

```javascript
import assert from 'node:assert/strict'
import * as api from './expired_content.mjs'

const row = { id: 1, version: 2, start: 0, end: 10, status: 'published' }
const save = (id, version) => version === 2
assert.equal(await api.archive([row, { ...row, version: 1 }], save, 20, 10), 1)
assert.equal(await api.archive([row], save, 19, 10), 0)
console.log('Passed')
```

## Source

Adapted from [RaisanWall · src/lib/offer-lifecycle.ts line 74](https://github.com/4Raisan/RaisanWall/blob/d292d607f38148bc135f85bbfc92c941b4e9e57b/src/lib/offer-lifecycle.ts#L74) by Rashen Anupama (4Raisan). Inventory T042 · [MIT license](../../LICENSE).
