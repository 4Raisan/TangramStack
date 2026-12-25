import assert from 'node:assert/strict'
import * as api from './utility_classes.mjs'

assert.equal(api.classes('px-2', false, { hidden: false }, 'px-4'), 'px-4')
assert.equal(api.classes('p-2', ['md:p-3', 'p-4']), 'md:p-3 p-4')
console.log('Passed')
