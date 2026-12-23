<h1><img src="assets/banner.svg" width="100%" alt="Electron Sender Gate"></h1>

Restrict a privileged Electron handler to the expected window, frame and URL.

![IPC event → Live window → Main frame → Invoke handler](assets/architecture.svg)

## Use in your project

Copy [electron_sender.mjs](electron_sender.mjs) into your project. Wrap ipcMain.handle or ipcMain.on handlers in the main process. Supply a trusted frame URL predicate and validate arguments in the handler. Keep navigation restricted.

## Run the example

Use Node.js 20+ for the example. Run [the example](example.mjs) beside the implementation with `node example.mjs`. It prints `Passed` when the checks succeed.

```javascript
import assert from 'node:assert/strict'
import * as api from './electron_sender.mjs'

const frame = { url: 'app://local/' }
const sender = { mainFrame: frame }
const wrapped = api.guard(() => ({ isDestroyed: () => false, webContents: sender }),
  url => url === 'app://local/', (_, id) => id)
assert.equal(wrapped({ sender, senderFrame: frame }, 4), 4)
assert.throws(() => wrapped({ sender: {}, senderFrame: frame }), /Untrusted/)
console.log('Passed')
```

## Source

Adapted from [OmniView · app/electron/main.cjs line 184](https://github.com/4Raisan/OmniView/blob/a0e9ffa1bd5d3e39006c443087af706be75957e4/app/electron/main.cjs#L184) by Rashen Anupama (4Raisan). Inventory T115 · [MIT license](../../LICENSE).
