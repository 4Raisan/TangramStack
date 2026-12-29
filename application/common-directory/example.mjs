import assert from 'node:assert/strict'
import * as api from './common_directory.mjs'

const files = ['project/src/index.js', 'project\\tests\\index.test.js']
assert.equal(api.commonDirectory(files), 'project/')
assert.equal(api.commonDirectory(['app/a.js', 'application/b.js']), '')
assert.equal(api.commonDirectory(['app/a.js', 'app/a.js']), 'app/')
assert.equal(api.commonDirectory(['app/a.js']), '')
assert.throws(() => api.commonDirectory(['../a.js', 'app/b.js']), RangeError)
console.log('Passed')
