import assert from 'node:assert/strict'
import * as api from './marked_section.mjs'

const template = 'A<!-- generated:start -->old<!-- generated:end -->Z'
const html = api.replaceSection(template, '<p>$1</p>')
assert.equal(html, 'A<!-- generated:start -->\n<p>$1</p>\n<!-- generated:end -->Z')
assert.throws(() => api.replaceSection(template + template, 'x'))
assert.throws(() => api.replaceSection('', 'x'))
console.log('Passed')
