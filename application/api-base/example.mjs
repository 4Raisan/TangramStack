import assert from 'node:assert/strict'
import * as api from './api_base.mjs'

assert.equal(api.apiBase(''), '/api')
assert.equal(api.apiBase('https://example.org/v1/'), 'https://example.org/v1/api')
assert.equal(api.apiBase('https://example.org/api/'), 'https://example.org/api')
console.log('Passed')
