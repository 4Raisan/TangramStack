import assert from 'node:assert/strict'
import * as api from './storage_selector.mjs'

const files = new Map()
const factories = new Map([['memory', () => ({
  get: key => files.get(key),
  put: (key, value) => files.set(key, value),
  remove: key => files.delete(key)
})]])
const store = await api.openStore('memory', factories)
store.put('demo', 2)
assert.equal(store.get('demo'), 2)
await assert.rejects(api.openStore('other', factories), /Unknown/)
console.log('Passed')
