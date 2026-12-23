<h1><img src="assets/banner.svg" width="100%" alt="Window Controls"></h1>

Connect title bar buttons to host commands and block closing during active work.

![Title bar click → Busy check → Host command → Window state](assets/architecture.svg)

## Use in your project

Copy [window_controls.mjs](window_controls.mjs) into your project. Bind these handlers to your minimize and close buttons. Check the busy state at click time and reuse close for the system close event. The host supplies the native window operations.

## Run the example

Use Node.js 20+ for the example. Run [the example](example.mjs) beside the implementation with `node example.mjs`. It prints `Passed` when the checks succeed.

```javascript
import assert from 'node:assert/strict'
import * as api from './window_controls.mjs'

let active = true
const events = []
const bar = api.controls({ busy: () => active, close: () => events.push('close'),
  minimize: () => events.push('minimize') })
assert.equal(bar.close(), false)
bar.minimize()
active = false
assert.equal(bar.close(), true)
assert.deepEqual(events, ['minimize', 'close'])
console.log('Passed')
```

## Source

Adapted from [YT-Duo · native/src/main.rs line 1313](https://github.com/4Raisan/YT-Duo/blob/85269718d55221f9e361a338d4db6d3baba8b93a/native/src/main.rs#L1313) by Rashen Anupama (4Raisan). Inventory T074 · [MIT license](../../LICENSE).
