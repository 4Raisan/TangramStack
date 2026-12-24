import assert from 'node:assert/strict'
import * as api from './email_confirmation.mjs'

const records = new Map()
import { createHash } from 'node:crypto'
records.set(createHash('sha256').update('demo').digest('hex'), { userId: 3, email: 'a@example.org' })
const run = work => work({
  claim: key => { const row = records.get(key); records.delete(key); return row },
  confirmEmail: id => id === 3
})
assert.equal(await api.confirm('demo', run), true)
assert.equal(await api.confirm('demo', run), false)
console.log('Passed')
