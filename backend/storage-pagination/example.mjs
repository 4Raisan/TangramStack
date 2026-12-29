import assert from 'node:assert/strict'
import * as api from './storage_pagination.mjs'

const page = ({ cursor }) => cursor
  ? { blobs: ['b'], hasMore: false }
  : { blobs: ['a'], hasMore: true, cursor: 'next' }
const items = []
for await (const item of api.objects(page, 'folder/')) items.push(item)
assert.deepEqual(items, ['a', 'b'])
const stalled = api.objects(() => ({ blobs: [], hasMore: true, cursor: 'same' }), '')
await assert.rejects(stalled.next(), /repeated/)
console.log('Passed')
