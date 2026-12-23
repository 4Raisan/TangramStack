import assert from 'node:assert/strict'
import * as api from './upload_type.mjs'

const bytes = new TextEncoder().encode('%PDF-1.7')
assert.equal(api.extension(bytes, 'application/pdf', ['application/pdf']), '.pdf')
assert.equal(api.extension(bytes, 'image/png', ['image/png']), null)
console.log('Passed')
