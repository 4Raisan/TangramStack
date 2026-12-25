<h1><img src="assets/banner.svg" width="100%" alt="Document HTML Sanitizer"></h1>

Apply a restricted DOMPurify policy to rendered markup and block active document elements.

![Rendered HTML → DOMPurify → Policy → Output](assets/architecture.svg)

## Use in your project

Copy [document_html_sanitizer.mjs](document_html_sanitizer.mjs) into your project. Install `dompurify`, import its default factory, and call `createDocumentSanitizer(window, createDOMPurify)` once. Use the returned callable on the final rendered markup immediately before inserting the result into an HTML container. This policy preserves text structure and tables while dropping inline styles, interactive elements, foreign namespaces and remote resources. Install `dompurify` and `jsdom@26` with npm beside the example for its offline assertions. Keep DOMPurify and your DOM runtime patched.

## Run the example

Use Node.js 20+ for the example. Run [the example](example.mjs) beside the implementation with `node example.mjs`. It prints `Passed` when the checks succeed.

```javascript
import assert from 'node:assert/strict'
import * as api from './document_html_sanitizer.mjs'

import { createRequire } from 'node:module'

const require = createRequire(import.meta.url)
const { JSDOM } = require('jsdom')
const createDOMPurify = require('dompurify')
const { window } = new JSDOM('')
try {
  const sanitize = api.createDocumentSanitizer(window, createDOMPurify)
  const safe = sanitize('<h1 style="color:red" data-id="a" onclick="return false">Title</h1>' +
    '<table><tr><th scope="col">Count</th><td colspan="2">2</td></tr></table>' +
    '<iframe src="https://example.com"></iframe><img src="https://example.com/image">' +
    '<script>console.log(1)</script><svg><title>Foreign</title></svg>')
  const container = window.document.createElement('div')
  container.innerHTML = safe
  assert.equal(container.querySelector('h1').outerHTML, '<h1>Title</h1>')
  assert.equal(container.querySelector('th').getAttribute('scope'), 'col')
  assert.equal(container.querySelector('td').colSpan, 2)
  assert.equal(container.querySelector('script, iframe, img, svg'), null)
} finally {
  window.close()
}
console.log('Passed')
```

## Source

Adapted from [OmniView · app/src/utils/safeHtml.js line 19](https://github.com/4Raisan/OmniView/blob/a0e9ffa1bd5d3e39006c443087af706be75957e4/app/src/utils/safeHtml.js#L19) by Rashen Anupama (4Raisan). Inventory T123 · [MIT license](../../LICENSE).
