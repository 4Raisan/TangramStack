import assert from 'node:assert/strict'
import * as api from './document_type_probe.mjs'

const bytes = value => new TextEncoder().encode(value)
assert.equal(api.probeDocument(bytes('%PDF-1.7')), 'pdf')
assert.equal(api.probeDocument(bytes('%PDF')), null)
assert.equal(api.probeDocument(bytes('PK\x05\x06')), 'zip')
assert.equal(api.probeDocument(bytes('RIFF0000WAVE')), 'wav')
assert.equal(api.probeDocument(bytes('RIFF0000WEBP')), 'webp')
assert.equal(api.probeDocument(bytes('RIFF0000AVI ')), null)
assert.equal(api.probeDocument(bytes('GIF89a')), 'gif')
assert.equal(api.probeDocument(bytes('plain text')), null)
console.log('Passed')
