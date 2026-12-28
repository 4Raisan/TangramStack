import assert from 'node:assert/strict'
import * as api from './optional_auth.mjs'

const middleware = api.optionalAuth((req, res) => res.status(401))
const response = { status: code => code }
const next = () => 'anonymous'
assert.equal(middleware({ headers: {} }, response, next), 'anonymous')
for (const authorization of ['', 'invalid']) {
  assert.equal(middleware({ headers: { authorization } }, response, next), 401)
}
console.log('Passed')
