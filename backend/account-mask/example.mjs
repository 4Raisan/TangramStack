import assert from 'node:assert/strict'
import * as api from './account_mask.mjs'

assert.equal(api.mask('0034 5678'), '••••5678')
assert.equal(api.mask('123'), '••••')
assert.equal(api.mask('enc:v1:payload'), '••••')
console.log('Passed')
