import assert from 'node:assert/strict'
import * as api from './download_adapter.mjs'

const blob = new Blob(['abc'])
const desktop = { saveFile(name, bytes) {
  assert.equal(name, 'file.txt')
  assert.equal(bytes.length, 3)
  return false
} }
assert.equal(await api.download(blob, 'file.txt', { desktop }), false)
const calls = []
await api.download(blob, 'file.txt', {
  URL: { createObjectURL: () => 'blob:test', revokeObjectURL: url => calls.push(url) },
  document: { body: { append() {} }, createElement: () => ({
    click() { calls.push(this.download) }, remove() {}
  }) },
  setTimeout: fn => fn()
})
assert.deepEqual(calls, ['file.txt', 'blob:test'])
console.log('Passed')
