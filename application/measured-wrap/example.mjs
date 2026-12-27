import assert from 'node:assert/strict'
import * as api from './measured_wrap.mjs'

assert.deepEqual(api.wrap('one two abcdef', 4, s => s.length), ['one', 'two', 'abcd', 'ef'])
assert.deepEqual(api.wrap('áb', 1, s => s.length), ['á', 'b'])
console.log('Passed')
