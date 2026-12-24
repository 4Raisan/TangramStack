import assert from 'node:assert/strict'
import * as api from './signed_session.mjs'

import { randomBytes } from 'node:crypto'
const secret = randomBytes(32)
const { id, token } = await api.issue(secret, 60, 0)
assert.equal(await api.verify(token, secret, 1000), id)
assert.equal(await api.verify(token, secret, 60000), null)
assert.equal(await api.verify(token.replace('.60.', '.90.'), secret, 0), null)
console.log('Passed')
