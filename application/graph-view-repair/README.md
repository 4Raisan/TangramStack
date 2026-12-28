<h1><img src="assets/banner.svg" width="100%" alt="Saved Graph View Repair"></h1>

Validate restored graph settings and discard filters that no longer correspond to the current document.

![Saved view → Graph → Repair → Viewport](assets/architecture.svg)

## Use in your project

Copy [graph_view_repair.mjs](graph_view_repair.mjs) into your project. Use after loading the current graph. Supply string node IDs and edge kinds. Empty filter arrays mean no restriction. The helper copies valid positions and defaults invalid pan or zoom values.

## Run the example

Use Node.js 20+ for the example. Run [the example](example.mjs) beside the implementation with `node example.mjs`. It prints `Passed` when the checks succeed.

```javascript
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
```

## Source

Adapted from [CodeWeb · app/app.js line 199](https://github.com/4Raisan/CodeWeb/blob/7c740b837f4bf176f8862b48576072c0d080e9e3/app/app.js#L199) by Rashen Anupama (4Raisan). Inventory T249 · [MIT license](../../LICENSE).
