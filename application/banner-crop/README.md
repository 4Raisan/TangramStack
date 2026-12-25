<h1><img src="assets/banner.svg" width="100%" alt="Banner Cropper"></h1>

Check image type and size, decode in the browser and scale to cover a 1200 × 400 canvas.

![Image → Decode → Cover → Canvas](assets/architecture.svg)

## Use in your project

Copy [banner_crop.mjs](banner_crop.mjs) into your project. Call in a browser and use the returned canvas with toBlob. Dimensions default to 1200 × 400. Limit input bytes before decoding and apply separate validation on the server. The example tests the geometry without a browser.

## Run the example

Use Node.js 20+ for the example. Run [the example](example.mjs) beside the implementation with `node example.mjs`. It prints `Passed` when the checks succeed.

```javascript
import assert from 'node:assert/strict'
import * as api from './banner_crop.mjs'

assert.deepEqual(api.cover(400, 400, 1200, 400), [0, -400, 1200, 1200])
assert.deepEqual(api.cover(2000, 400, 1200, 400), [-400, 0, 2000, 400])
await assert.rejects(api.crop({ type: 'text/plain' }), TypeError)
console.log('Passed')
```

## Source

Adapted from [YakKeeper · src/lib/banner-image.ts line 1](https://github.com/4Raisan/YakKeeper/blob/50ea8b10362fb04a5246a28b185ae5d3eb791352/src/lib/banner-image.ts#L1) by Rashen Anupama (4Raisan). Inventory T104 · [MIT license](../../LICENSE).
