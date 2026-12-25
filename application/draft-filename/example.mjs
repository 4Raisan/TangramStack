import assert from 'node:assert/strict'
import * as api from './draft_filename.mjs'

const key = api.draftFilename('C:\\Reports\\draft.txt', true)
assert.match(key, /^[a-f0-9]{32}\.json$/)
assert.equal(api.draftFilename('c:/reports/folder/../Draft.txt', true), key)
assert.match(api.draftFilename('\\\\server\\share\\draft.txt', true), /^[a-f0-9]{32}\.json$/)
assert.notEqual(api.draftFilename('/Docs/a', false), api.draftFilename('/docs/a', false))
assert.throws(() => api.draftFilename('C:draft.txt', true), TypeError)
assert.throws(() => api.draftFilename('\\draft.txt', true), TypeError)
console.log('Passed')
