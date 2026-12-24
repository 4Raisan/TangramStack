import assert from 'node:assert/strict'
import * as api from './same_origin.mjs'

const request = origin => new Request('https://example.org/save', {
  method: 'POST', headers: origin ? { Origin: origin } : {}
})
assert.ok(api.sameOrigin(request('https://example.org')))
assert.ok(!api.sameOrigin(request('https://example.org:444')))
assert.ok(!api.sameOrigin(request()))
console.log('Passed')
