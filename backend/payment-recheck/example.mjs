import assert from 'node:assert/strict'
import * as api from './payment_recheck.mjs'

const order = { id: 'a', paymentId: 'p', amount: 2500, currency: 'USD' }
const live = { ...order, orderId: 'a', status: 'settled' }
assert.equal(await api.recheck(order, () => live), 'confirmed')
assert.equal(await api.recheck(order, () => ({ ...live, amount: 25 })), 'mismatch')
console.log('Passed')
