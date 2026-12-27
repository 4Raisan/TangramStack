<h1><img src="assets/banner.svg" width="100%" alt="Panel Docking"></h1>

Remove a pane and reinsert it beside a target using the selected edge.

![Drag → Tree → Target → Dock](assets/architecture.svg)

## Use in your project

Copy [panel_docking.mjs](panel_docking.mjs) into your project. Start with a validated binary tree of unique pane IDs. The returned tree shares untouched layout data with its input. Treat both as immutable and store the original for undo.

## Run the example

Use Node.js 20+ for the example. Run [the example](example.mjs) beside the implementation with `node example.mjs`. It prints `Passed` when the checks succeed.

```javascript
import assert from 'node:assert/strict'
import * as api from './panel_docking.mjs'

const tree = { axis: 'x', fraction: 0.3, first: 'a', second: 'b' }
assert.deepEqual(api.dock(tree, 'a', 'b', 'bottom'),
  { axis: 'y', fraction: 0.5, first: 'b', second: 'a' })
assert.equal(api.dock(tree, 'a', 'missing', 'left'), tree)
assert.equal(tree.first, 'a')
console.log('Passed')
```

## Source

Adapted from [LearningEdge · frontend/lib/docking.ts line 24](https://github.com/4Raisan/LearningEdge/blob/89acef2d29b4863df41e3a96ee4101c6ef8fbccd/frontend/lib/docking.ts#L24) by Rashen Anupama (4Raisan). Inventory T161 · [MIT license](../../LICENSE).
