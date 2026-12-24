import assert from 'node:assert/strict'
import * as api from './role_gate.mjs'

const gate = api.requireRole('editor')
const check = user => gate({ user }, { sendStatus: n => n }, () => 200)
assert.equal(check(null), 401)
assert.equal(check({ role: 'reader' }), 403)
assert.equal(check({ role: 'editor' }), 200)
console.log('Passed')
