import assert from 'node:assert/strict'
import * as api from './object_storage.mjs'

const objects = new Map()
const store = api.storage({ put: objects.set.bind(objects), get: objects.get.bind(objects),
  delete: objects.delete.bind(objects) }, 'team')
store.put('a.txt', 'demo', 'text/plain')
assert.equal(store.get('a.txt'), 'demo')
assert.throws(() => store.get('../private'))
assert.ok(store.remove('a.txt'))
console.log('Passed')
