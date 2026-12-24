import assert from 'node:assert/strict'
import * as api from './test_planner.mjs'

const rules = { src: 'unit', 'src/api': 'integration' }
const file = { status: 'M', path: 'src/api/data.js' }
assert.deepEqual(api.plan([file], rules), ['integration', 'unit'])
assert.equal(api.plan([{ ...file, status: 'R100' }], rules), null)
assert.deepEqual(api.plan([{ status: 'M', path: 'README.md' }], rules), [])
console.log('Passed')
