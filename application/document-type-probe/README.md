<h1><img src="assets/banner.svg" width="100%" alt="Document Type Probe"></h1>

Infer a viewer type from the file signature when the extension alone is unreliable.

![File prefix → Signatures → Container → Result](assets/architecture.svg)

## Use in your project

Copy [document_type_probe.mjs](document_type_probe.mjs) into your project. Pass the first 12 or more bytes as a `Uint8Array`. Route a recognized format to its parser and validate the full file there. `null` means the prefix did not match the supported list. ZIP-based Office files return `zip`; use a bounded archive parser to inspect their internal structure. The probe covers PDF, ZIP, common raster images, WAVE, WebP and generic compound files.

## Run the example

Use Node.js 20+ for the example. Run [the example](example.mjs) beside the implementation with `node example.mjs`. It prints `Passed` when the checks succeed.

```javascript
import assert from 'node:assert/strict'
import * as api from './document_type_probe.mjs'

const bytes = value => new TextEncoder().encode(value)
assert.equal(api.probeDocument(bytes('%PDF-1.7')), 'pdf')
assert.equal(api.probeDocument(bytes('%PDF')), null)
assert.equal(api.probeDocument(bytes('PK\x05\x06')), 'zip')
assert.equal(api.probeDocument(bytes('RIFF0000WAVE')), 'wav')
assert.equal(api.probeDocument(bytes('RIFF0000WEBP')), 'webp')
assert.equal(api.probeDocument(bytes('RIFF0000AVI ')), null)
assert.equal(api.probeDocument(bytes('GIF89a')), 'gif')
assert.equal(api.probeDocument(bytes('plain text')), null)
console.log('Passed')
```

## Source

Adapted from [OmniView · app/src/utils/fileHelpers.js line 82](https://github.com/4Raisan/OmniView/blob/a0e9ffa1bd5d3e39006c443087af706be75957e4/app/src/utils/fileHelpers.js#L82) by Rashen Anupama (4Raisan). Inventory T122 · [MIT license](../../LICENSE).
