import assert from 'node:assert/strict'
import * as api from './upload_retry.mjs'

const item = { requestId: 'abc', file: { name: 'a', type: 'text/plain', size: 1, sha256: 'a'.repeat(64) } }
assert.equal(api.retry([item], structuredClone(item)), item)
assert.equal(api.retry([], item), null)
assert.throws(() => api.retry([item], { ...item, text: 'other' }), { status: 409 })
console.log('Passed')
