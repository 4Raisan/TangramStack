<h1><img src="assets/banner.svg" width="100%" alt="Saved Layout Validator"></h1>

Restore a panel tree only when its structure and pane membership are valid.

![Storage → Tree → Panes → Restore](assets/architecture.svg)

## Use in your project

Copy [saved_layout.mjs](saved_layout.mjs) into your project. Pass a saved JSON string and the exact allowed pane IDs. Split fractions must be between 0.15 and 0.85. Supply a known-good fallback tree and persist only the layout fields.

## Run the example

Use Node.js 20+ for the example. Run [the example](example.mjs) beside the implementation with `node example.mjs`. It prints `Passed` when the checks succeed.

```javascript
import assert from 'node:assert/strict'
import * as api from './saved_layout.mjs'

const layout = { axis: 'x', fraction: 0.4, first: 'a', second: 'b' }
const read = raw => api.restore(raw, ['a', 'b'], layout)
assert.deepEqual(read('{'), layout)
assert.deepEqual(read(JSON.stringify({ ...layout, first: 'b' })), layout)
assert.equal(read(JSON.stringify({ ...layout, axis: 'y' })).axis, 'y')
console.log('Passed')
```

## Source

Adapted from [LearningEdge · frontend/lib/docking.ts line 12](https://github.com/4Raisan/LearningEdge/blob/89acef2d29b4863df41e3a96ee4101c6ef8fbccd/frontend/lib/docking.ts#L12) by Rashen Anupama (4Raisan). Inventory T160 · [MIT license](../../LICENSE).
