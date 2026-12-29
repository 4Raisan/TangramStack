import assert from 'node:assert/strict'
import * as api from './graph_document_normalization.mjs'

const input = JSON.parse(`{
  "nodes": [
    {"id":" b ","type":"module","file":"src\\\\index.js"},
    {"id":"a","name":"Start","position":{"x":7,"y":2}},
    {"id":" a "},
    {"id":"__proto__"}
  ],
  "positions":{"a":{"x":0,"y":3,"pinned":true},"__proto__":{"x":1,"y":2}},
  "edges":[
    {"id":"link","from":"a","to":"b","confidence":1.5},
    {"id":"link","source":"a","target":"b","confidence":0,"inferred":true},
    {"source":"a","target":"missing"}
  ]
}`)
const graph = api.normalizeGraphDocument(input)
assert.equal(graph.schemaVersion, 'codeweb/1')
assert.deepEqual(graph.stats, { totalNodes: 3, totalEdges: 2 })
assert.equal(graph.nodes.find(node => node.id === 'b').source.path, 'src/index.js')
assert.deepEqual(graph.positions.a, { x: 0, y: 3, pinned: true })
assert.equal(graph.positions.__proto__.x, 1)
assert.deepEqual(graph.edges.map(edge => edge.id), ['link', 'link~2'])
assert.equal(graph.edges[1].confidence, 0)
assert.deepEqual(graph.diagnostics.map(item => item.code), ['duplicate-node-id', 'invalid-confidence', 'dangling-edge'])
assert.equal(input.nodes[0].id, ' b ')
assert.throws(() => api.normalizeGraphDocument({}), TypeError)
console.log('Passed')
