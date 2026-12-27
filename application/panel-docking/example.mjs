import assert from 'node:assert/strict'
import * as api from './panel_docking.mjs'

const tree = { axis: 'x', fraction: 0.3, first: 'a', second: 'b' }
assert.deepEqual(api.dock(tree, 'a', 'b', 'bottom'),
  { axis: 'y', fraction: 0.5, first: 'b', second: 'a' })
assert.equal(api.dock(tree, 'a', 'missing', 'left'), tree)
assert.equal(tree.first, 'a')
console.log('Passed')
