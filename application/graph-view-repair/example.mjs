import assert from 'node:assert/strict'
import * as api from './graph_view_repair.mjs'

const graph = { nodes: [{ id: 'a' }], edges: [{ kind: 'uses' }] }
const view = api.repair({
  scale: 50, focusIds: ['a', 'b'], activeEdgeKinds: ['missing'],
  positions: { a: { x: 3, y: 4 }, b: { x: 0, y: 0 } }
}, graph)
assert.deepEqual(view.focusIds, ['a'])
assert.deepEqual(view.activeEdgeKinds, [])
assert.deepEqual(Object.keys(view.positions), ['a'])
assert.equal(view.scale, 8)
assert.equal(api.repair(null, graph).scale, 1)
console.log('Passed')
