import assert from 'node:assert/strict'
import * as api from './storage_errors.mjs'

const result = api.publicError(new Error('Store has been suspended for account abc'))
assert.equal(result.code, 'STORAGE_SUSPENDED')
assert.ok(!JSON.stringify(result).includes('abc'))
assert.equal(api.publicError(null).status, 503)
console.log('Passed')
