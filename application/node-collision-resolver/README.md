<h1><img src="assets/banner.svg" width="100%" alt="Node Collision Resolver"></h1>

Separate overlapping graph nodes using their displayed dimensions.

![Layout → Geometry → Relaxation → Result](assets/architecture.svg)

## Use in your project

Copy [node_collision_resolver.mjs](node_collision_resolver.mjs) into your project. Pass an array of nodes with center coordinates x and y, positive width and height, and an optional fixed flag. The resolver copies its input, relaxes pairs along the shortest separating axis, then places unresolved movable nodes below the existing layout. A fixed pair can keep overlapping. Pairwise passes suit small graph views.

## Run the example

Use Node.js 20+ for the example. Run [the example](example.mjs) beside the implementation with `node example.mjs`. It prints `Passed` when the checks succeed.

```javascript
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
```

## Source

Adapted from [CodeWeb · app/graph-core.js line 522](https://github.com/4Raisan/CodeWeb/blob/7c740b837f4bf176f8862b48576072c0d080e9e3/app/graph-core.js#L522) by Rashen Anupama (4Raisan). Inventory T180 · [MIT license](../../LICENSE).
