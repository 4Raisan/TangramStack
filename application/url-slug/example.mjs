import assert from 'node:assert/strict'
import * as api from './url_slug.mjs'

assert.equal(api.slug(' Café & Tea! '), 'cafe-tea')
assert.equal(api.slug('a long title', 2), 'a')
assert.equal(api.slug('...'), 'post')
console.log('Passed')
