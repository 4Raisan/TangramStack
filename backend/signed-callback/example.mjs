import assert from 'node:assert/strict'
import * as api from './signed_callback.mjs'

let reads = 0
const handle = api.callback({ verify: () => null, lookup: () => ++reads, apply: assert.fail })
assert.equal(await handle(Buffer.from('unverified'), {}), 400)
assert.equal(reads, 0)
console.log('Passed')
