import assert from 'node:assert/strict'
import * as api from './session_revalidation.mjs'

let closed = false
const clients = new Set([{ userId: 1, validate: () => null, close: () => { closed = true } }])
const refresh = api.refresher(clients)
const first = refresh()
assert.equal(first, refresh())
await first
assert.ok(closed && clients.size === 0)
console.log('Passed')
