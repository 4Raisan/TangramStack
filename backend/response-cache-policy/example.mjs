import assert from 'node:assert/strict'
import * as api from './response_cache_policy.mjs'

assert.equal(api.cachePolicy(), 'private, no-store')
assert.equal(api.cachePolicy({ shared: true }), 'public, max-age=60')
assert.equal(api.cachePolicy({ shared: true, status: 403 }), 'private, no-store')
assert.equal(api.cachePolicy({ shared: true, method: 'POST' }), 'private, no-store')
console.log('Passed')
