<h1><img src="assets/banner.svg" width="100%" alt="Retryable Object Cleanup"></h1>

Leave failed deletions claimed and retry on the next run without reopening the attachment race.

![Claimed rows → Delete object → Update state → Next run](assets/architecture.svg)

## Use in your project

Copy [object_cleanup.mjs](object_cleanup.mjs) into your project. Pass current claimed rows from your queue. Keep claims exclusive until deletion is recorded. Use immutable keys, idempotent storage removal and a conditional finish operation. Review failures before retrying persistent errors.

## Run the example

Use Node.js 20+ for the example. Run [the example](example.mjs) beside the implementation with `node example.mjs`. It prints `Passed` when the checks succeed.

```javascript
import assert from 'node:assert/strict'
import * as api from './object_cleanup.mjs'

const rows = [{ key: 'a', state: 'claimed' }, { key: 'b', state: 'pending' }]
const failed = await api.cleanup(rows, () => { throw Error('offline') }, assert.fail)
assert.equal(failed.length, 1)
const removed = []
assert.deepEqual(await api.cleanup(rows, key => removed.push(key), () => true), [])
assert.deepEqual(removed, ['a'])
console.log('Passed')
```

## Source

Adapted from [RaisanWall · src/lib/offer-lifecycle.ts line 105](https://github.com/4Raisan/RaisanWall/blob/d292d607f38148bc135f85bbfc92c941b4e9e57b/src/lib/offer-lifecycle.ts#L105) by Rashen Anupama (4Raisan). Inventory T045 · [MIT license](../../LICENSE).
