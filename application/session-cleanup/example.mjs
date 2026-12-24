import assert from 'node:assert/strict'
import * as api from './session_cleanup.mjs'

const removed = []
const store = { removeItem: key => removed.push(key) }
assert.equal(api.cleanup(403, 'NO_ROLE', store, assert.fail), false)
assert.ok(api.cleanup(403, 'SESSION_REVOKED', store, () => {}))
assert.deepEqual(removed, ['token', 'user'])
console.log('Passed')
