import assert from 'node:assert/strict'
import * as api from './order_total.mjs'

const order = { minor: 1250, currency: 'USD' }
assert.ok(api.matches(order, '12.5', 'USD'))
assert.ok(!api.matches(order, '12.501', 'USD'))
assert.ok(!api.matches(order, '12.50', 'EUR'))
console.log('Passed')
