<h1><img src="assets/banner.svg" width="100%" alt="Graph Lookup Indexes"></h1>

Build reusable node and edge lookup tables for traversal and filtering.

![Graph → Index → Adjacency → Traversal](assets/architecture.svg)

## Use in your project

Copy [graph_lookup_indexes.mjs](graph_lookup_indexes.mjs) into your project. Build the indexes once per graph snapshot. Provide unique node ids and directed edges with source and target ids. Edges with missing endpoints are skipped. Parallel edges count independently and self-loops contribute twice to degree. Rebuild after changing the graph.

## Run the example

Use Node.js 20+ for the example. Run [the example](example.mjs) beside the implementation with `node example.mjs`. It prints `Passed` when the checks succeed.

```javascript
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
```

## Source

Adapted from [CodeWeb · app/graph-core.js line 416](https://github.com/4Raisan/CodeWeb/blob/7c740b837f4bf176f8862b48576072c0d080e9e3/app/graph-core.js#L416) by Rashen Anupama (4Raisan). Inventory T179 · [MIT license](../../LICENSE).
