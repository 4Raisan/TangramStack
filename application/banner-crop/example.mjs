import assert from 'node:assert/strict'
import * as api from './banner_crop.mjs'

assert.deepEqual(api.cover(400, 400, 1200, 400), [0, -400, 1200, 1200])
assert.deepEqual(api.cover(2000, 400, 1200, 400), [-400, 0, 2000, 400])
await assert.rejects(api.crop({ type: 'text/plain' }), TypeError)
console.log('Passed')
