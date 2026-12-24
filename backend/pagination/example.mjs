import assert from 'node:assert/strict'
import * as api from './pagination.mjs'

const result = api.page({ page: '2', limit: '900' }, 101)
assert.equal(result.offset, 100)
assert.equal(result.pages, 2)
assert.throws(() => api.page({ page: '-1' }, 10))
console.log('Passed')
