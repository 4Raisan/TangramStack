import assert from 'node:assert/strict'
import * as api from './expired_content.mjs'

const row = { id: 1, version: 2, start: 0, end: 10, status: 'published' }
const save = (id, version) => version === 2
assert.equal(await api.archive([row, { ...row, version: 1 }], save, 20, 10), 1)
assert.equal(await api.archive([row], save, 19, 10), 0)
console.log('Passed')
