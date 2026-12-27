import assert from 'node:assert/strict'
import * as api from './saved_layout.mjs'

const layout = { axis: 'x', fraction: 0.4, first: 'a', second: 'b' }
const read = raw => api.restore(raw, ['a', 'b'], layout)
assert.deepEqual(read('{'), layout)
assert.deepEqual(read(JSON.stringify({ ...layout, first: 'b' })), layout)
assert.equal(read(JSON.stringify({ ...layout, axis: 'y' })).axis, 'y')
console.log('Passed')
