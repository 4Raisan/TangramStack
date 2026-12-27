<h1><img src="assets/banner.svg" width="100%" alt="Source Offset Locator"></h1>

Index line starts once and use binary search to convert parser offsets into line numbers.

![Source → Index → Lookup → Result](assets/architecture.svg)

## Use in your project

Copy [source_offset_locator.mjs](source_offset_locator.mjs) into your project. Build once per source string, then call lineAt with a zero-based JavaScript UTF-16 offset. LF advances the line, including the LF in CRLF. Other Unicode separators are part of the current line. End-of-file offsets are accepted.

## Run the example

Use Node.js 20+ for the example. Run [the example](example.mjs) beside the implementation with `node example.mjs`. It prints `Passed` when the checks succeed.

```javascript
import assert from 'node:assert/strict'
import * as api from './source_offset_locator.mjs'

const locate = api.createOffsetLocator('😀\r\nbeta\n')
assert.deepEqual([0, 2, 3, 4, 8, 9].map(locate), [1, 1, 1, 2, 2, 3])
assert.equal(api.createOffsetLocator('')(0), 1)
assert.throws(() => locate(-1), RangeError)
console.log('Passed')
```

## Source

Adapted from [CodeWeb · app/codebase-parser.js line 135](https://github.com/4Raisan/CodeWeb/blob/7c740b837f4bf176f8862b48576072c0d080e9e3/app/codebase-parser.js#L135) by Rashen Anupama (4Raisan). Inventory T171 · [MIT license](../../LICENSE).
