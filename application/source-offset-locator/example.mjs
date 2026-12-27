import assert from 'node:assert/strict'
import * as api from './source_offset_locator.mjs'

const locate = api.createOffsetLocator('😀\r\nbeta\n')
assert.deepEqual([0, 2, 3, 4, 8, 9].map(locate), [1, 1, 1, 2, 2, 3])
assert.equal(api.createOffsetLocator('')(0), 1)
assert.throws(() => locate(-1), RangeError)
console.log('Passed')
