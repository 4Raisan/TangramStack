import assert from 'node:assert/strict'
import * as api from './direct_upload.mjs'

const file = new File(['abc'], 'sample.txt')
const events = []
const result = await api.upload(file, 'attempt-1', {
  reserve(meta) {
    assert.equal(meta.sha256.length, 64)
    return { id: 4 }
  },
  transfer(ticket, bytes) { events.push(bytes.byteLength) },
  confirm(id) { events.push(id); return 'saved' }
})
assert.deepEqual(events, [3, 4])
assert.equal(result, 'saved')
await assert.rejects(api.upload(file, 'large', {}, 2), RangeError)
console.log('Passed')
