<h1><img src="assets/banner.svg" width="100%" alt="Graph Fingerprint"></h1>

Derive a document identifier for associating saved view state with the correct graph.

![Graph → Fields → Digest → Storage](assets/architecture.svg)

## Use in your project

Copy [graph_fingerprint.mjs](graph_fingerprint.mjs) into your project. Use as a local saved-view lookup key for a graph snapshot. Node order, edge order, schema and listed topology fields affect the result. Labels and presentation fields are excluded. Store a full document identifier where collisions must be ruled out. This string is only a non-cryptographic lookup key.

## Run the example

Use Node.js 20+ for the example. Run [the example](example.mjs) beside the implementation with `node example.mjs`. It prints `Passed` when the checks succeed.

```javascript
import assert from 'node:assert/strict'
import * as api from './graph_fingerprint.mjs'

const document = {
  nodes: [{ id: 'a', kind: 'file', label: 'A' }, { id: 'b', kind: 'file' }],
  edges: [{ source: 'a', target: 'b', kind: 'IMPORTS', id: 'edge' }],
}
const key = api.fingerprintDocument(document)
assert.match(key, /^kg-[0-9a-f]{8}$/)
const edited = structuredClone(document)
edited.nodes[0].label = 'Renamed'
assert.equal(api.fingerprintDocument(edited), key)
edited.edges[0].target = 'a'
assert.notEqual(api.fingerprintDocument(edited), key)
assert.notEqual(api.fingerprintDocument({ ...document, nodes: [...document.nodes].reverse() }), key)
console.log('Passed')
```

## Source

Adapted from [CodeWeb · app/graph-core.js line 845](https://github.com/4Raisan/CodeWeb/blob/7c740b837f4bf176f8862b48576072c0d080e9e3/app/graph-core.js#L845) by Rashen Anupama (4Raisan). Inventory T181 · [MIT license](../../LICENSE).
