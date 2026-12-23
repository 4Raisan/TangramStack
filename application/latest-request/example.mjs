import assert from 'node:assert/strict'
import * as api from './latest_request.mjs'

const gate = api.requestGate()
const first = gate.begin()
const last = gate.begin()
assert.equal(first(), false)
assert.equal(last(), true)
gate.invalidate()
assert.equal(last(), false)
console.log('Passed')
