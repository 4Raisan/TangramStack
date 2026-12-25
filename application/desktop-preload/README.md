<h1><img src="assets/banner.svg" width="100%" alt="Desktop Preload Bridge"></h1>

Expose named renderer operations through contextBridge and keep raw Electron IPC inside the preload script.

![Page → Preload → Main → Events](assets/architecture.svg)

## Use in your project

Copy [desktop_preload.mjs](desktop_preload.mjs) into your project. Call `exposeDesktop(contextBridge, ipcRenderer)` from your Electron preload. Bundle the module and its preload entry as a single CommonJS preload file for a sandboxed renderer. Keep context isolation and sandboxing enabled. Register trusted `get-version` and `check-updates` handlers in main and send `update-status` to the intended window. Main still owns sender, argument and authorization checks. Call the returned unsubscribe function when the UI unmounts. The example uses local Electron-shaped adapters.

## Run the example

Use Node.js 20+ for the example. Run [the example](example.mjs) beside the implementation with `node example.mjs`. It prints `Passed` when the checks succeed.

```javascript
import assert from 'node:assert/strict'
import * as api from './desktop_preload.mjs'

import { EventEmitter } from 'node:events'

const ipc = new EventEmitter()
ipc.invoke = async (...args) => args
let bridge
api.exposeDesktop({ exposeInMainWorld(name, exposed) {
  assert.equal(name, 'desktop')
  bridge = exposed
}}, ipc)
assert.deepEqual(Object.keys(bridge), ['getVersion', 'checkUpdates', 'onUpdateStatus'])
assert.deepEqual(await bridge.getVersion(), ['get-version'])
assert.deepEqual(await bridge.checkUpdates('extra-channel'), ['check-updates', false])
assert.deepEqual(await bridge.checkUpdates(true), ['check-updates', true])
const payloads = []
const unsubscribe = bridge.onUpdateStatus((...args) => payloads.push(args))
ipc.emit('update-status', { sender: ipc }, { ready: true })
unsubscribe()
ipc.emit('update-status', {}, {})
assert.deepEqual(payloads, [[{ ready: true }]])
console.log('Passed')
```

## Source

Adapted from [OmniView · app/electron/preload.cjs line 4](https://github.com/4Raisan/OmniView/blob/a0e9ffa1bd5d3e39006c443087af706be75957e4/app/electron/preload.cjs#L4) by Rashen Anupama (4Raisan). Inventory T116 · [MIT license](../../LICENSE).
