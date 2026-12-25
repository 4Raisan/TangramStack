import assert from 'node:assert/strict'
import * as api from './recent_document_menu.mjs'

const values = new Map()
const storage = {
  getItem: key => values.get(key) ?? null,
  setItem: (key, value) => values.set(key, String(value)),
  removeItem: key => values.delete(key),
}
const history = api.recentDocuments(storage, { limit: 2 })
history.remember({ id: 'a', name: 'Report', bytes: [1, 2] })
assert.ok(!('bytes' in JSON.parse(values.get('recent-documents-v1'))[0]))
history.remember({ id: 'b', name: 'Report' })
assert.deepEqual(history.list().map(item => item.id), ['b', 'a'])
history.remember({ id: 'c', name: 'Notes' })
history.remember({ id: 'b', name: 'Updated report' })
assert.deepEqual(history.list().map(({ id, name }) => [id, name]), [['b', 'Updated report'], ['c', 'Notes']])
assert.ok(history.list().every(item => Number.isFinite(item.openedAt) && !('bytes' in item)))
history.clear()
assert.deepEqual(history.list(), [])
storage.setItem('recent-documents-v1', '{bad json')
assert.deepEqual(history.list(), [])
console.log('Passed')
