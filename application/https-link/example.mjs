import assert from 'node:assert/strict'
import * as api from './https_link.mjs'

assert.equal(api.href('https://example.org/?a=1&b=2'), 'https://example.org/?a=1&amp;b=2')
assert.throws(() => api.href('http://example.org'))
assert.throws(() => api.href('https://user@example.org'))
console.log('Passed')
