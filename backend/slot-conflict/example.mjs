import assert from 'node:assert/strict'
import * as api from './slot_conflict.mjs'

const detail = { code: '23P01', constraint: 'bookings_no_overlap' }
assert.equal(api.translate({ meta: detail }).status, 409)
assert.equal(api.translate(detail).code, 'SLOT_TAKEN')
assert.throws(() => api.translate(new Error('database offline')), /offline/)
console.log('Passed')
