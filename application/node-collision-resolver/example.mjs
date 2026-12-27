import assert from 'node:assert/strict'
import * as api from './node_collision_resolver.mjs'

const nodes = Array.from({ length: 5 }, (_, id) => ({ id, x: 0, y: 0, width: 30, height: 20, fixed: id === 0 }))
for (const passes of [0, 32]) {
  const placed = api.separateNodes(nodes, { gap: 4, passes })
  for (const [index, a] of placed.entries()) {
    for (const b of placed.slice(index + 1)) {
      assert(Math.abs(a.x - b.x) >= 34 || Math.abs(a.y - b.y) >= 24)
    }
  }
  assert.deepEqual(placed[0], nodes[0])
}
assert(nodes.every(node => node.x === 0 && node.y === 0))
console.log('Passed')
