<h1><img src="assets/banner.svg" width="100%" alt="Desktop and Browser Download Adapter"></h1>

Save a file through a desktop bridge or a browser download.

![Blob → Runtime → Save → Cleanup](assets/architecture.svg)

## Use in your project

Copy [download_adapter.mjs](download_adapter.mjs) into your project. Call from a user gesture. The optional desktop.saveFile bridge receives a filename and bytes and must enforce its own destination policy. Browser success means a download was requested. Native cancellation returns directly without a second attempt.

## Run the example

Use Node.js 20+ for the example. Run [the example](example.mjs) beside the implementation with `node example.mjs`. It prints `Passed` when the checks succeed.

```javascript
import assert from 'node:assert/strict'
import * as api from './download_adapter.mjs'

const blob = new Blob(['abc'])
const desktop = { saveFile(name, bytes) {
  assert.equal(name, 'file.txt')
  assert.equal(bytes.length, 3)
  return false
} }
assert.equal(await api.download(blob, 'file.txt', { desktop }), false)
const calls = []
await api.download(blob, 'file.txt', {
  URL: { createObjectURL: () => 'blob:test', revokeObjectURL: url => calls.push(url) },
  document: { body: { append() {} }, createElement: () => ({
    click() { calls.push(this.download) }, remove() {}
  }) },
  setTimeout: fn => fn()
})
assert.deepEqual(calls, ['file.txt', 'blob:test'])
console.log('Passed')
```

## Source

Adapted from [OmniView · app/src/utils/fileHelpers.js line 315](https://github.com/4Raisan/OmniView/blob/a0e9ffa1bd5d3e39006c443087af706be75957e4/app/src/utils/fileHelpers.js#L315) by Rashen Anupama (4Raisan). Inventory T261 · [MIT license](../../LICENSE).
