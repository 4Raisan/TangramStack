import assert from 'node:assert/strict'
import * as api from './stored_upload.mjs'

import { createHash } from 'node:crypto'
const item = { key: 'a', type: 'text/plain', size: 2, sha256: createHash('sha256').update('ok').digest('hex') }
const open = () => ({ ...item, body: [Buffer.from('ok')] })
assert.equal(await api.verifyUpload(item, open, 10), true)
assert.equal(await api.verifyUpload({ ...item, sha256: 'bad' }, open, 10), false)
console.log('Passed')
