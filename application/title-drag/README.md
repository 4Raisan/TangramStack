<h1><img src="assets/banner.svg" width="100%" alt="Draggable Title Label"></h1>

Begin a native drag on a primary press over the title without stealing button clicks.

![Pointer down → Target → Host → Unmount](assets/architecture.svg)

## Use in your project

Copy [title_drag.mjs](title_drag.mjs) into your project. Attach to a dedicated text label in a desktop webview. Supply the window framework’s native drag operation. Child elements and secondary clicks pass through. Remove the listener on unmount.

## Run the example

Use Node.js 20+ for the example. Run [the example](example.mjs) beside the implementation with `node example.mjs`. It prints `Passed` when the checks succeed.

```javascript
import assert from 'node:assert/strict'
import * as api from './title_drag.mjs'

let count = 0
const label = {
  addEventListener(type, fn) { this.press = fn },
  removeEventListener(type, fn) { if (this.press === fn) delete this.press }
}
const dispose = api.titleDrag(label, () => count++)
const event = { button: 0, isPrimary: true, target: label, preventDefault() {} }
label.press({ ...event, target: {} })
label.press({ ...event, button: 2 })
label.press(event)
assert.equal(count, 1)
dispose()
assert.equal(label.press, undefined)
console.log('Passed')
```

## Source

Adapted from [YT-Duo · native/src/main.rs line 1303](https://github.com/4Raisan/YT-Duo/blob/85269718d55221f9e361a338d4db6d3baba8b93a/native/src/main.rs#L1303) by Rashen Anupama (4Raisan). Inventory T075 · [MIT license](../../LICENSE).
