<h1><img src="assets/banner.svg" width="100%" alt="Shared Media Deletion Guard"></h1>

Read live references with a revision number and claim an unreferenced file only while that revision is current.

![Pending key → References → Revision guard → Worker](assets/architecture.svg)

## Use in your project

Copy [media_claim.mjs](media_claim.mjs) into your project. Inject an atomic snapshot returning a revision and Set of referenced keys. The claim must update only a pending row at that same revision. Every attachment writer must increment the revision and exclude claimed keys in its transaction.

## Run the example

Use Node.js 20+ for the example. Run [the example](example.mjs) beside the implementation with `node example.mjs`. It prints `Passed` when the checks succeed.

```javascript
import assert from 'node:assert/strict'
import * as api from './media_claim.mjs'

const snapshot = () => ({ revision: 3, referenced: new Set(['cover']) })
const claim = (key, revision) => revision === 4
assert.equal(await api.claimUnused('cover', snapshot, assert.fail), 'in-use')
assert.equal(await api.claimUnused('old', snapshot, claim), 'retry')
assert.equal(await api.claimUnused('old', snapshot, () => true), 'claimed')
console.log('Passed')
```

## Source

Adapted from [RaisanWall · src/lib/offer-lifecycle.ts line 95](https://github.com/4Raisan/RaisanWall/blob/d292d607f38148bc135f85bbfc92c941b4e9e57b/src/lib/offer-lifecycle.ts#L95) by Rashen Anupama (4Raisan). Inventory T044 · [MIT license](../../LICENSE).
