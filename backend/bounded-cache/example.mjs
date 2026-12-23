import assert from 'node:assert/strict'
import * as api from './bounded_cache.mjs'

let calls = 0
const read = api.cache(() => ++calls, { capacity: 1, clock: () => 0 })
assert.equal(await read('a'), await read('a'))
assert.equal(await read('a', true), 2)
await read('b')
assert.equal(await read('a'), 4)
console.log('Passed')
