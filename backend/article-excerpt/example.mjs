import assert from 'node:assert/strict'
import * as api from './article_excerpt.mjs'

assert.equal(api.excerpt('**Tea** & coffee', 'markdown'), 'Tea & coffee')
assert.equal(api.excerpt('<p>One &amp; two</p>', 'html'), 'One & two')
assert.equal(api.excerpt('Hello', 'html', 3), 'Hel')
assert.equal(api.excerpt('<p>One</p><p>Two</p>', 'html'), 'One Two')
console.log('Passed')
