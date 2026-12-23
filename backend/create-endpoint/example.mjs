import assert from 'node:assert/strict'
import * as api from './create_endpoint.mjs'

const post = api.createEndpoint(() => 7, body => body?.name, (owner, name) => ({ owner, name }))
const request = body => new Request('https://example.org', { method: 'POST', body })
assert.equal((await post(request(JSON.stringify({ name: 'sample' })))).status, 201)
assert.equal((await post(request('{'))).status, 400)
console.log('Passed')
