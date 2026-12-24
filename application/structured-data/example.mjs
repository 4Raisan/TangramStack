import assert from 'node:assert/strict'
import * as api from './structured_data.mjs'

const fields = { '@type': 'Article', headline: 'A </script> example' }
const encoded = api.jsonLd(fields)
assert.ok(!encoded.includes('<'))
assert.equal(JSON.parse(encoded).headline, fields.headline)
console.log('Passed')
