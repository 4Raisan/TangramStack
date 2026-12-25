<h1><img src="assets/banner.svg" width="100%" alt="Current PDF Page Tracker"></h1>

Use binary search on page positions to update the current page while scrolling.

![Layout → Viewport → Search → Indicator](assets/architecture.svg)

## Use in your project

Copy [current_pdf_page.mjs](current_pdf_page.mjs) into your project. Cache page tops in increasing order and measure them in the same document coordinate system as `scrollTop`. Rebuild the cache after layout, zoom or rotation. Call `currentPage(tops, { scrollTop, clientHeight, scrollHeight })` on scroll. It returns a one-based page number or `null` for a hidden or empty viewport. Gaps between pages count toward the earlier page, and a scrollable viewport near the bottom selects the last page.

## Run the example

Use Node.js 20+ for the example. Run [the example](example.mjs) beside the implementation with `node example.mjs`. It prints `Passed` when the checks succeed.

```javascript
import assert from 'node:assert/strict'
import * as api from './current_pdf_page.mjs'

const tops = [10, 120, 420, 630]
const view = scrollTop => ({ scrollTop, clientHeight: 100, scrollHeight: 650 })
assert.equal(api.currentPage(tops, view(0)), 1)
assert.equal(api.currentPage(tops, view(69)), 1)
assert.equal(api.currentPage(tops, view(70)), 2)
assert.equal(api.currentPage(tops, view(380)), 3)
assert.equal(api.currentPage(tops, view(549)), 4)
assert.equal(api.currentPage([], view(0)), null)
assert.equal(api.currentPage(tops, { ...view(0), clientHeight: 0 }), null)
console.log('Passed')
```

## Source

Adapted from [OmniView · app/src/viewers/pdfViewer.js line 309](https://github.com/4Raisan/OmniView/blob/a0e9ffa1bd5d3e39006c443087af706be75957e4/app/src/viewers/pdfViewer.js#L309) by Rashen Anupama (4Raisan). Inventory T124 · [MIT license](../../LICENSE).
