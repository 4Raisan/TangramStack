<h1><img src="assets/banner.svg" width="100%" alt="Viewer-Only Text Selection"></h1>

Read selected editor or document text while excluding content outside the viewer and code line decorations.

![Viewer → Editor → Document → Text](assets/architecture.svg)

## Use in your project

Copy [viewer_selection.mjs](viewer_selection.mjs) into your project. Pass the viewer element. Mark code content with data-line-text and keep gutters outside those elements. Only focused textareas and single DOM ranges entirely inside the viewer are supported. Install jsdom@26 for the Node example.

## Run the example

Use Node.js 20+ for the example. Run [the example](example.mjs) beside the implementation with `node example.mjs`. It prints `Passed` when the checks succeed.

```javascript
import assert from 'node:assert/strict'
import * as api from './viewer_selection.mjs'

import { createRequire } from 'node:module'
const { JSDOM } = createRequire(import.meta.url)('jsdom')
const doc = new JSDOM('<main>1<span data-line-text>one</span>2<span data-line-text>two</span></main><aside>outside</aside>').window.document
const viewer = doc.querySelector('main')
const range = doc.createRange()
range.selectNodeContents(viewer)
doc.getSelection().addRange(range)
assert.equal(api.selectedText(viewer), 'one\ntwo')
doc.getSelection().selectAllChildren(doc.body)
assert.equal(api.selectedText(viewer), '')
console.log('Passed')
```

## Source

Adapted from [OmniView · app/src/utils/selectedText.js line 1](https://github.com/4Raisan/OmniView/blob/a0e9ffa1bd5d3e39006c443087af706be75957e4/app/src/utils/selectedText.js#L1) by Rashen Anupama (4Raisan). Inventory T247 · [MIT license](../../LICENSE).
