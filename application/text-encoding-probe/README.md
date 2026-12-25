<h1><img src="assets/banner.svg" width="100%" alt="Text Encoding Probe"></h1>

Recognize UTF-16 text before applying a binary-file heuristic.

![Byte sample → Decode → Scan → Result](assets/architecture.svg)

## Use in your project

Copy [text_encoding_probe.mjs](text_encoding_probe.mjs) into your project. Pass a bounded `Uint8Array` prefix to `textEncoding`. Set `partial: true` only for a prefix cut before the end of the file. The probe recognizes UTF-16 only with a byte-order mark and accepts ordinary UTF-8 without one. Treat the result as a hint and validate the complete stream while decoding. Legacy encodings and UTF-32 are outside the probe.

## Run the example

Use Node.js 20+ for the example. Run [the example](example.mjs) beside the implementation with `node example.mjs`. It prints `Passed` when the checks succeed.

```javascript
import assert from 'node:assert/strict'
import * as api from './text_encoding_probe.mjs'

const bytes = (...values) => Uint8Array.from(values)
assert.equal(api.textEncoding(bytes(0xff, 0xfe, 0x41, 0)), 'utf-16le')
assert.equal(api.textEncoding(bytes(0xfe, 0xff, 0, 0x41)), 'utf-16be')
assert.equal(api.textEncoding(bytes(0xff, 0xfe, 0, 0, 65, 0, 0, 0)), null)
assert.equal(api.textEncoding(bytes(0xff, 0xfe, 0x41)), null)
assert.equal(api.textEncoding(bytes(0x41, 0, 0x42)), null)
assert.equal(api.textEncoding(bytes(0x90)), null)
assert.equal(api.textEncoding(new TextEncoder().encode('alpha β')), 'utf-8')
assert.equal(api.textEncoding(bytes(65, 0xe2, 0x82)), null)
assert.equal(api.textEncoding(bytes(65, 0xe2, 0x82), { partial: true }), 'utf-8')
console.log('Passed')
```

## Source

Adapted from [OmniView · app/src/utils/fileHelpers.js line 58](https://github.com/4Raisan/OmniView/blob/a0e9ffa1bd5d3e39006c443087af706be75957e4/app/src/utils/fileHelpers.js#L58) by Rashen Anupama (4Raisan). Inventory T121 · [MIT license](../../LICENSE).
