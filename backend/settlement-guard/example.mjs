import assert from 'node:assert/strict'
import * as api from './settlement_guard.mjs'

const order = { id: 7, status: 'pending' }
const save = (_, from, to) => { order.status = to; return true }
assert.equal(await api.settle(order, 'charge', save), 'applied')
assert.equal(await api.settle(order, 'refund', save), 'applied')
assert.equal(await api.settle(order, 'charge', save), 'duplicate')
console.log('Passed')
