import assert from 'node:assert/strict'
import * as api from './event_delivery.mjs'

const received = []
const clients = [1, 2].map(userId => ({ userId, send: () => received.push(userId) }))
await api.deliver(clients, { kind: 'user', value: 2 }, 'refresh', {})
assert.deepEqual(received, [2])
await assert.rejects(api.deliver(clients, {}, 'refresh', {}))
console.log('Passed')
