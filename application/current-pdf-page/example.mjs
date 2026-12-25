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
