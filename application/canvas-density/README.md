<h1><img src="assets/banner.svg" width="100%" alt="High-DPI Canvas Budget"></h1>

Scale the backing canvas to device density with a cap of 2× to limit pixel work.

![CSS size → Density → Buffer → Draw](assets/architecture.svg)

## Use in your project

Copy [canvas_density.mjs](canvas_density.mjs) into your project. Size the canvas with CSS before measuring. Call on resize or display changes. Reapply drawing state when resized is true. Use the returned scale factors with setTransform for CSS pixel coordinates. Zero-size canvases return null.

## Run the example

Use Node.js 20+ for the example. Run [the example](example.mjs) beside the implementation with `node example.mjs`. It prints `Passed` when the checks succeed.

```javascript
import assert from 'node:assert/strict'
import * as api from './canvas_density.mjs'

const canvas = { clientWidth: 300, clientHeight: 150 }
assert.equal(api.resize(canvas, 3).scaleX, 2)
assert.equal(canvas.width, 600)
assert.equal(api.resize(canvas, 3).resized, false)
canvas.clientHeight = 0
assert.equal(api.resize(canvas, 2), null)
console.log('Passed')
```

## Source

Adapted from Portfolio (private project) by Rashen Anupama (4Raisan). Inventory T210 · [MIT license](../../LICENSE).
