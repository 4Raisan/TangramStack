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
