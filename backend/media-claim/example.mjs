import assert from 'node:assert/strict'
import * as api from './media_claim.mjs'

const snapshot = () => ({ revision: 3, referenced: new Set(['cover']) })
const claim = (key, revision) => revision === 4
assert.equal(await api.claimUnused('cover', snapshot, assert.fail), 'in-use')
assert.equal(await api.claimUnused('old', snapshot, claim), 'retry')
assert.equal(await api.claimUnused('old', snapshot, () => true), 'claimed')
console.log('Passed')
