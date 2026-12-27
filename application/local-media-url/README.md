<h1><img src="assets/banner.svg" width="100%" alt="Local Media URL Adapter"></h1>

Convert a native file path into a webview media URL only when the Tauri runtime is present.

![Selected file → Runtime → Asset protocol → Player](assets/architecture.svg)

## Use in your project

Copy [local_media_url.mjs](local_media_url.mjs) into your project. Install @tauri-apps/api v2 and pass isTauri from its core module as the runtime probe. Configure the asset protocol scope and media policy in the host. Only pass paths approved by the user. Empty results indicate that playback is unavailable.

## Run the example

Use Node.js 20+ for the example. Run [the example](example.mjs) beside the implementation with `node example.mjs`. It prints `Passed` when the checks succeed.

```javascript
import assert from 'node:assert/strict'
import * as api from './local_media_url.mjs'

const load = async () => ({ convertFileSrc: path => 'asset://local/' + encodeURIComponent(path) })
assert.equal(await api.mediaUrl('clip 1.mp4', () => false), '')
assert.equal(await api.mediaUrl('clip 1.mp4', () => true, load), 'asset://local/clip%201.mp4')
console.log('Passed')
```

## Source

Adapted from [LearningEdge · frontend/lib/tauriApi.ts line 206](https://github.com/4Raisan/LearningEdge/blob/89acef2d29b4863df41e3a96ee4101c6ef8fbccd/frontend/lib/tauriApi.ts#L206) by Rashen Anupama (4Raisan). Inventory T167 · [MIT license](../../LICENSE).
