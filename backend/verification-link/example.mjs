import assert from 'node:assert/strict'
import * as api from './verification_link.mjs'

let record, link
await api.issue({ page: 'https://example.org/verify', userId: 1, email: 'a@example.org',
  save: row => { record = row }, send: (_, url) => { link = url } })
const token = new URL(link).searchParams.get('token')
assert.equal(token.length, 64)
assert.notEqual(record.digest, token)
console.log('Passed')
