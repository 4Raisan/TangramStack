import assert from 'node:assert/strict'
import * as api from './public_id.mjs'

const seen = new Set()
const id = await api.allocate('request', value => {
  seen.add(value)
  return seen.size === 2
})
assert.match(id, /^[0-9]{4}$/)
assert.equal(seen.size, 2)
await assert.rejects(api.allocate('request', () => false, 2), /limit/)
console.log('Passed')
