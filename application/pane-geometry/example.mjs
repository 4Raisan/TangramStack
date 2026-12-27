import assert from 'node:assert/strict'
import * as api from './pane_geometry.mjs'

const tree = { axis: 'x', fraction: 0.5, first: 'a', second: 'b' }
assert.equal(api.layout(tree, new Set(['b']), 101, 40).get('b').width, 101)
const boxes = api.layout(tree, new Set(['a', 'b']), 101, 40)
assert.equal(boxes.get('b').width + boxes.get('a').width, 101)
console.log('Passed')
