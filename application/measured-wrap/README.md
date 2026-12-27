<h1><img src="assets/banner.svg" width="100%" alt="Measured Text Wrapping"></h1>

Break text using measured glyph widths and split a token when it cannot fit on one line.

![Paragraph → Font metrics → Long token → Output](assets/architecture.svg)

## Use in your project

Copy [measured_wrap.mjs](measured_wrap.mjs) into your project. Pass a width function such as text => ctx.measureText(text).width after setting the canvas font. Whitespace is collapsed within a paragraph. A single grapheme wider than the limit stays intact.

## Run the example

Use Node.js 20+ for the example. Run [the example](example.mjs) beside the implementation with `node example.mjs`. It prints `Passed` when the checks succeed.

```javascript
import assert from 'node:assert/strict'
import * as api from './measured_wrap.mjs'

assert.deepEqual(api.wrap('one two abcdef', 4, s => s.length), ['one', 'two', 'abcd', 'ef'])
assert.deepEqual(api.wrap('áb', 1, s => s.length), ['á', 'b'])
console.log('Passed')
```

## Source

Adapted from [LearningEdge · frontend/lib/renderer/layout.ts line 57](https://github.com/4Raisan/LearningEdge/blob/89acef2d29b4863df41e3a96ee4101c6ef8fbccd/frontend/lib/renderer/layout.ts#L57) by Rashen Anupama (4Raisan). Inventory T163 · [MIT license](../../LICENSE).
