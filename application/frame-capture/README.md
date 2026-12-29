<h1><img src="assets/banner.svg" width="100%" alt="Deterministic Frame Capture"></h1>

Seek by frame number and allow the browser to repaint before capturing each frame.

![Frame → Timeline → Browser → Capture](assets/architecture.svg)

## Use in your project

Copy [frame_capture.mjs](frame_capture.mjs) into your project. Pass a Puppeteer-compatible page exposing window.__seek(seconds). Load fonts and assets first. Consume frames in order with for await. The example uses a page double and needs no browser.

## Run the example

Use Node.js 20+ for the example. Run [the example](example.mjs) beside the implementation with `node example.mjs`. It prints `Passed` when the checks succeed.

```javascript
import assert from 'node:assert/strict'
import * as api from './frame_capture.mjs'

const calls = []
const page = {
  evaluate: async (_, t) => calls.push(t ?? 'paint'),
  screenshot: async ({type}) => type
}
for await (const frame of api.capture(page, 2, 4)) assert.equal(frame, 'png')
assert.deepEqual(calls, [0, 'paint', 0.25, 'paint'])
await assert.rejects(api.capture(page, 2, 0).next(), RangeError)
console.log('Passed')
```

## Source

Adapted from MotionGraphics · `explainer/render.mjs` line 60 by Rashen Anupama (4Raisan). Inventory T289 · [MIT license](../../LICENSE).
