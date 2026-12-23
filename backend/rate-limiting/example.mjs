import assert from 'node:assert/strict'
import * as api from './rate_limiting.mjs'

let now = 0
const config = { max: 1, windowMs: 100, clock: () => now }
const check = api.limiter(config)
assert.equal(await check('user'), 200)
assert.equal(await check('user'), 429)
now = 100
assert.equal(await check('user'), 200)
assert.equal(await api.limiter({ ...config, increment: async () => { throw Error() } })('user'), 503)
console.log('Passed')
