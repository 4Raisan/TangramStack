<h1><img src="assets/banner.svg" width="100%" alt="Popup Shade"></h1>

Dim the parent window while a popup is active and restore it when the matching popup closes.

![Popup opens → Overlay → Popup closes → Parent](assets/architecture.svg)

## Use in your project

Copy [popup_shade.mjs](popup_shade.mjs) into your project. Use a dedicated, non-focusable overlay inside a positioned parent. The host popup should sit above it and manage keyboard focus. Each call replaces the previous owner.

## Run the example

Use Node.js 20+ for the example. Run [the example](example.mjs) beside the implementation with `node example.mjs`. It prints `Passed` when the checks succeed.

```javascript
import assert from 'node:assert/strict'
import * as api from './popup_shade.mjs'

const layer = { style: {}, setAttribute() {} }
const show = api.popupShade(layer)
const closeOld = show()
const closeCurrent = show()
closeOld()
assert.equal(layer.hidden, false)
closeCurrent()
assert.equal(layer.hidden, true)
console.log('Passed')
```

## Source

Adapted from [Hannah · src/ModernControls.cs line 562](https://github.com/4Raisan/Hannah/blob/edbaa2c940b13f3eca2863ae5a16450b10a2c7f7/src/ModernControls.cs#L562) by Rashen Anupama (4Raisan). Inventory T069 · [MIT license](../../LICENSE).
