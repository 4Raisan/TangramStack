<h1><img src="assets/banner.svg" width="100%" alt="Split-Pane Geometry"></h1>

Convert nested split fractions into rectangles for visible panels.

![Panel tree → Collapse → Split → Boxes](assets/architecture.svg)

## Use in your project

Copy [pane_geometry.mjs](pane_geometry.mjs) into your project. Supply a validated binary split tree with unique string leaves and a Set of visible pane IDs. Dimensions are whole pixels. Divider thickness is excluded from this calculation.

## Run the example

Use Node.js 20+ for the example. Run [the example](example.mjs) beside the implementation with `node example.mjs`. It prints `Passed` when the checks succeed.

```javascript
import assert from 'node:assert/strict'
import * as api from './pane_geometry.mjs'

const tree = { axis: 'x', fraction: 0.5, first: 'a', second: 'b' }
assert.equal(api.layout(tree, new Set(['b']), 101, 40).get('b').width, 101)
const boxes = api.layout(tree, new Set(['a', 'b']), 101, 40)
assert.equal(boxes.get('b').width + boxes.get('a').width, 101)
console.log('Passed')
```

## Source

Adapted from [LearningEdge · frontend/lib/docking.ts line 39](https://github.com/4Raisan/LearningEdge/blob/89acef2d29b4863df41e3a96ee4101c6ef8fbccd/frontend/lib/docking.ts#L39) by Rashen Anupama (4Raisan). Inventory T162 · [MIT license](../../LICENSE).
