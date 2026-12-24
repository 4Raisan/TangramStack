<h1><img src="assets/banner.svg" width="100%" alt="Deduplicated Visit Signal"></h1>

Derive a path-specific client key before recording a visit to a valid page.

![Page request → Client key → Daily digest → Unique insert](assets/architecture.svg)

## Use in your project

Copy [visit_signal.mjs](visit_signal.mjs) into your project. Pass canonical paths and a trusted client identifier. Use a private random secret and an atomic insert-if-absent store with a unique digest column. Apply your retention and consent policy. The day boundary is UTC.

## Run the example

Use Node.js 20+ for the example. Run [the example](example.mjs) beside the implementation with `node example.mjs`. It prints `Passed` when the checks succeed.

```javascript
import assert from 'node:assert/strict'
import * as api from './visit_signal.mjs'

const seen = new Set()
const args = { path: '/news', client: 'visitor', secret: Buffer.alloc(32), now: 0,
  exists: path => path === '/news',
  insert: key => { if (seen.has(key)) return false; seen.add(key); return true } }
assert.ok(await api.visit(args))
assert.ok(!await api.visit(args))
assert.ok(await api.visit({ ...args, now: 86400000 }))
console.log('Passed')
```

## Source

Adapted from [RaisanWall · src/pages/api/visit.ts line 16](https://github.com/4Raisan/RaisanWall/blob/d292d607f38148bc135f85bbfc92c941b4e9e57b/src/pages/api/visit.ts#L16) by Rashen Anupama (4Raisan). Inventory T049 · [MIT license](../../LICENSE).
