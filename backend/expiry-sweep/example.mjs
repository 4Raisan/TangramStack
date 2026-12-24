import assert from 'node:assert/strict'
import * as api from './expiry_sweep.mjs'

let now = 0
const run = api.throttle(() => ['expired'], 50, () => now)
assert.deepEqual(await run(), ['expired'])
assert.deepEqual(await run(), [])
now = 50
assert.deepEqual(await run(), ['expired'])
console.log('Passed')
