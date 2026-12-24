import assert from 'node:assert/strict'
import * as api from './quote_cache.mjs'

let time = 0, calls = 0
const get = api.quotes(() => ++calls, 100, () => time)
assert.equal((await get()).rate, 1)
assert.equal((await get()).rate, 1)
time = 100
assert.equal((await get()).rate, 2)
console.log('Passed')
