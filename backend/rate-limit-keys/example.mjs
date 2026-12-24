import assert from 'node:assert/strict'
import * as api from './rate_limit_keys.mjs'

const secret = Buffer.alloc(32, 1)
const keys = api.keys(secret, '::ffff:192.0.2.1', 42)
assert.equal(keys[0], api.keys(secret, '192.0.2.1')[0])
assert.equal(keys.length, 2)
assert.ok(!keys[0].includes('192.0.2.1'))
console.log('Passed')
