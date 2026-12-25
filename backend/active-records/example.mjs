import assert from 'node:assert/strict'
import * as api from './active_records.mjs'

const removed = []
const store = {
  list: () => [0, 4, 7].map(t => ({ id: String(t), createdAt: t, version: 1, expiresAt: 90 })),
  removeIfCurrent: (id, version) => removed.push([id, version])
}
assert.deepEqual((await api.active(store, 10, 10)).map(r => r.id), ['7', '4'])
assert.deepEqual(removed, [['0', 1]])
console.log('Passed')
