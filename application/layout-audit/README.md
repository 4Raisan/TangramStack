<h1><img src="assets/banner.svg" width="100%" alt="Layout Collision Audit"></h1>

Report boxes outside the frame and overlapping pairs, including captions passed as boxes.

![Measured boxes → Frame bounds → Pair overlaps → Issue list](assets/architecture.svg)

## Use in your project

Copy [layout_audit.mjs](layout_audit.mjs) into your project. Pass measured rectangles in one coordinate space, each with a unique id and x, y, width, height. Filter intentional overlays first. The pair scan is quadratic and assumes axis-aligned boxes.

## Run the example

Use Node.js 20+ for the example. Run [the example](example.mjs) beside the implementation with `node example.mjs`. It prints `Passed` when the checks succeed.

```javascript
import assert from 'node:assert/strict'
import * as api from './layout_audit.mjs'

const box = { id: 'a', x: 0, y: 0, width: 5, height: 5 }
const boxes = [box, { ...box, x: 5, id: 'b' }, { ...box, x: 8, id: 'c' }]
assert.deepEqual(api.audit(boxes, 10, 10), { outside: ['c'], overlaps: [['b', 'c']] })
console.log('Passed')
```

## Source

Adapted from [LearningEdge · frontend/lib/renderer/layout.ts line 754](https://github.com/4Raisan/LearningEdge/blob/89acef2d29b4863df41e3a96ee4101c6ef8fbccd/frontend/lib/renderer/layout.ts#L754) by Rashen Anupama (4Raisan). Inventory T164 · [MIT license](../../LICENSE).
