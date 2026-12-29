<h1><img src="assets/banner.svg" width="100%" alt="Graph Document Validator and Normalizer"></h1>

Validate graph records and normalize nodes and edges for display.

![Graph input → Nodes → Edges → Document](assets/architecture.svg)

## Use in your project

Copy [graph_document_normalization.mjs](graph_document_normalization.mjs) into your project. Pass a parsed JSON object to `normalizeGraphDocument`. The result has CodeWeb node and edge records, a position map, and capped diagnostics. Invalid records and links whose endpoints are absent are skipped. Top-level positions override inline positions. Keep the source document if you need viewer-specific settings or nested metadata. Apply a byte budget before JSON parsing large imports and escape text in the presentation layer.

## Run the example

Use Node.js 20+ for the example. Run [the example](example.mjs) beside the implementation with `node example.mjs`. It prints `Passed` when the checks succeed.

```javascript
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
```

## Source

Adapted from [CodeWeb · app/graph-core.js line 212](https://github.com/4Raisan/CodeWeb/blob/7c740b837f4bf176f8862b48576072c0d080e9e3/app/graph-core.js#L212) by Rashen Anupama (4Raisan). Inventory T266 · [MIT license](../../LICENSE).
