<h1><img src="assets/banner.svg" width="100%" alt="Typed Tauri Command Bridge"></h1>

Lazy-load Tauri core and invoke a named Rust command with typed frontend results.

![Frontend → Tauri core → Rust → Result](assets/architecture.svg)

## Use in your project

Copy [tauri_command.mjs](tauri_command.mjs) into your project. Install @tauri-apps/api v2 in your Tauri app. Bind trusted command names during setup and validate results with a decoder. The JSDoc generic carries its return type into checked JavaScript. Enforce permissions in Rust. The example injects a local adapter.

## Run the example

Use Node.js 20+ for the example. Run [the example](example.mjs) beside the implementation with `node example.mjs`. It prints `Passed` when the checks succeed.

```javascript
import assert from 'node:assert/strict'
import * as api from './tauri_command.mjs'

const label = api.command('label', value => {
  if (typeof value !== 'string') throw new TypeError('Expected a label')
  return value
}, async () => ({ invoke: async (name, args) => args[name] }))
assert.equal(await label({ label: 'Ready' }), 'Ready')
await assert.rejects(label({ label: 2 }), TypeError)
console.log('Passed')
```

## Source

Adapted from [LearningEdge · frontend/lib/tauriApi.ts line 201](https://github.com/4Raisan/LearningEdge/blob/89acef2d29b4863df41e3a96ee4101c6ef8fbccd/frontend/lib/tauriApi.ts#L201) by Rashen Anupama (4Raisan). Inventory T166 · [MIT license](../../LICENSE).
