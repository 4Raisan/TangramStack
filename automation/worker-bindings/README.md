<h1><img src="assets/banner.svg" width="100%" alt="Worker Binding Injector"></h1>

Validate the Wrangler config and insert D1 and KV identifiers from Actions secrets before a production build.

![Wrangler JSON → Check project → Find bindings → Build config](assets/architecture.svg)

## Use in your project

Copy [worker_bindings.mjs](worker_bindings.mjs) into your project. Call during your build with parsed Wrangler JSON and IDs from the deployment environment. Use a JSONC parser for commented files. The returned copy is intended for the deployment step. Keep generated files out of Git.

## Run the example

Use Node.js 20+ for the example. Run [the example](example.mjs) beside the implementation with `node example.mjs`. It prints `Passed` when the checks succeed.

```javascript
import assert from 'node:assert/strict'
import * as api from './worker_bindings.mjs'

const source = { name: 'demo', d1_databases: [{ binding: 'DB' }], kv_namespaces: [{ binding: 'SESSION' }] }
const ids = { name: 'demo', database: 'db-id', namespace: 'kv-id' }
assert.equal(api.configure(source, ids).kv_namespaces[0].id, 'kv-id')
assert.equal(source.kv_namespaces[0].id, undefined)
assert.throws(() => api.configure(source, { ...ids, name: 'other' }))
console.log('Passed')
```

## Source

Adapted from [RaisanWall · .github/workflows/wall.yml line 29](https://github.com/4Raisan/RaisanWall/blob/d292d607f38148bc135f85bbfc92c941b4e9e57b/.github/workflows/wall.yml#L29) by Rashen Anupama (4Raisan). Inventory T038 · [MIT license](../../LICENSE).
