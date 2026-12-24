import assert from 'node:assert/strict'
import * as api from './webhook_redaction.mjs'

const event = { items: [{ email: 'a@example.org' }], id: 7 }
const safe = api.redact(event)
assert.equal(safe.items[0].email, '[redacted]')
assert.equal(safe.id, 7)
assert.equal(event.items[0].email, 'a@example.org')
console.log('Passed')
