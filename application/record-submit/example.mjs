import assert from 'node:assert/strict'
import * as api from './record_submit.mjs'

const calls = []
const request = (path, options) => {
  calls.push([path, options.method])
  return { ok: true }
}
await api.submit(request, '/items/', {})
await api.submit(request, '/items', {}, 0)
assert.deepEqual(calls, [['/items', 'POST'], ['/items/0', 'PATCH']])
await assert.rejects(api.submit(() => ({ ok: false, status: 409 }), '/items', {}))
console.log('Passed')
