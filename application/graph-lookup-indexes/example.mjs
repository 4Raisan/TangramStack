import assert from 'node:assert/strict'
import * as api from './graph_lookup_indexes.mjs'

const loop = { source: 'b', target: 'b' }
const edge = { source: 'a', target: 'b' }
const a = { id: 'a' }
const index = api.createIndexes({
  nodes: [a, { id: 'b' }, { id: 'isolated' }],
  edges: [edge, loop, { source: 'a', target: 'missing' }],
})
assert.equal(index.nodesById.get('a'), a)
assert.deepEqual(index.outgoing.get('a'), [edge])
assert.deepEqual(index.incoming.get('b'), [edge, loop])
assert.equal(index.degree.get('b'), 3)
assert.equal(index.degree.get('isolated'), 0)
console.log('Passed')
