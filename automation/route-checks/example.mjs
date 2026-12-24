import assert from 'node:assert/strict'
import * as api from './route_checks.mjs'

let calls = 0
const send = () => new Response(null, { status: ++calls === 1 ? 503 : 200 })
const result = await api.probe('https://example.org', ['/'], { send })
assert.equal(result.get('/'), 200)
assert.equal(calls, 2)
console.log('Passed')
