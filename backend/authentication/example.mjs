import assert from 'node:assert/strict'
import * as api from './authentication.mjs'

const verify = () => ({ id: 7, tokenVersion: 3 })
const lookup = id => ({ id, active: true, tokenVersion: 3 })
assert.equal((await api.verifySession('sample', verify, lookup)).id, 7)
await assert.rejects(api.verifySession('sample', verify, id => ({ ...lookup(id), tokenVersion: 4 })), /Revoked/)
console.log('Passed')
