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
