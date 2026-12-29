<h1><img src="assets/banner.svg" width="100%" alt="Automatic Graph Layout Engine"></h1>

Calculate initial graph positions while respecting saved layout information.

![Visible nodes → Card sizes → Saved points → Layout](assets/architecture.svg)

## Use in your project

Copy [automatic_graph_layout.mjs](automatic_graph_layout.mjs) into your project. Call `computeLayout(document, options)` with the graph nodes you intend to draw. It returns position and layer-radius maps for the automatic ring layout. Supply a dimensions callback for your rendered card sizes and pass saved positions as options.positions or document.positions. Every usable saved position is fixed. Saved cards can overlap each other. The collision checks compare cards pairwise, so use a visible subset for large graphs. Grid and force modes and edge routing are outside this extraction.

## Run the example

Use Node.js 20+ for the example. Run [the example](example.mjs) beside the implementation with `node example.mjs`. It prints `Passed` when the checks succeed.

```javascript
import assert from 'node:assert/strict'
import * as api from './automatic_graph_layout.mjs'

const nodes = [
  { id: 'customer', kind: 'model' },
  { id: 'service', source: { path: 'src/customer-service.js' } },
  { id: 'products', kind: 'route' },
  { id: '__proto__', kind: 'route' }
]
const size = { width: 150, height: 52 }
const options = { dimensions: () => size }
const baseline = api.computeLayout({ nodes }, options)
const positions = { customer: baseline.positions.service }
const layout = api.computeLayout({ nodes, positions }, options)
assert.deepEqual(layout, api.computeLayout({ nodes: [...nodes].reverse(), positions }, options))
assert.deepEqual(layout.positions.customer, baseline.positions.service)
assert.notDeepEqual(layout.positions.service, baseline.positions.service)
assert.ok(Number.isFinite(layout.positions.__proto__.x))
assert.equal(Object.keys(layout.layerRadii).length, 3)
const points = Object.values(layout.positions)
for (const [index, a] of points.entries()) {
  for (const b of points.slice(index + 1)) {
    assert.ok(Math.abs(a.x - b.x) >= size.width || Math.abs(a.y - b.y) >= size.height)
  }
}
assert.throws(() => api.computeLayout({ nodes }, { gap: 0 }), RangeError)
console.log('Passed')
```

## Source

Adapted from [CodeWeb · app/graph-core.js line 607](https://github.com/4Raisan/CodeWeb/blob/7c740b837f4bf176f8862b48576072c0d080e9e3/app/graph-core.js#L607) by Rashen Anupama (4Raisan). Inventory T268 · [MIT license](../../LICENSE).
