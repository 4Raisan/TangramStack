<h1><img src="assets/banner.svg" width="100%" alt="Copy Confirmation"></h1>

Temporarily replace the copy glyph with a check mark after a successful copy.

![Clipboard → Success → Repeat → Restore](assets/architecture.svg)

## Use in your project

Copy [copy_feedback.mjs](copy_feedback.mjs) into your project. Pass a clipboard writer and a renderer that updates the icon and accessible label. Call dispose when unmounting. Handle rejected clipboard promises in your UI. Only the latest request can show success.

## Run the example

Use Node.js 20+ for the example. Run [the example](example.mjs) beside the implementation with `node example.mjs`. It prints `Passed` when the checks succeed.

```javascript
import assert from 'node:assert/strict'
import * as api from './copy_feedback.mjs'

let state, next
const timers = {
  setTimeout(fn) { next = fn; return fn },
  clearTimeout(fn) { if (fn === next) next = undefined }
}
const button = api.copyFeedback(async text => {
  if (!text) throw new Error('Empty')
}, value => { state = value }, 500, timers)
await button.copy('a')
const first = next
await button.copy('b')
first()
assert.equal(state, 'copied')
next()
assert.equal(state, 'copy')
await assert.rejects(button.copy(''), /Empty/)
assert.equal(state, 'copy')
button.dispose()
assert.equal(next, undefined)
console.log('Passed')
```

## Source

Adapted from [Hannah · src/ModernControls.cs line 363](https://github.com/4Raisan/Hannah/blob/edbaa2c940b13f3eca2863ae5a16450b10a2c7f7/src/ModernControls.cs#L363) by Rashen Anupama (4Raisan). Inventory T068 · [MIT license](../../LICENSE).
