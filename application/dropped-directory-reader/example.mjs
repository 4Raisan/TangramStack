import assert from 'node:assert/strict'
import * as api from './dropped_directory_reader.mjs'

const file = (name, text) => ({ name, size: text.length, text: async () => text })
const entry = source => ({ name: source.name, isFile: true, file: callback => callback(source) })
const batches = [[entry(file('a.txt', 'A'))], [entry(file('b.txt', 'long'))], []]
const directory = {
  name: 'folder', isDirectory: true,
  createReader: () => ({ readEntries: callback => callback(batches.shift()) }),
}
const transfer = { items: [
  { kind: 'file', webkitGetAsEntry: () => directory },
  { kind: 'file', getAsFile: () => file('c.txt', 'C') },
] }
assert.deepEqual(await api.recordsFromDrop(transfer, { maxFileBytes: 1 }), [
  { path: 'folder/a.txt', bytes: 1, text: 'A' },
  { path: 'folder/b.txt', bytes: 4, text: '' },
  { path: 'c.txt', bytes: 1, text: 'C' },
])
assert.deepEqual(await api.recordsFromDrop({ files: [file('local.txt', 'local')] }), [
  { path: 'local.txt', bytes: 5, text: 'local' },
])
console.log('Passed')
