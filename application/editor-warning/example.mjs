import assert from 'node:assert/strict'
import * as api from './editor_warning.mjs'

const host = new EventTarget()
let accepted = false
const editor = api.guard(host, () => accepted)
editor.setDirty(true)
assert.equal(editor.close(() => assert.fail()), false)
accepted = true
let closed = false
assert.equal(editor.close(() => { closed = true }), true)
assert.ok(closed)
editor.dispose()
console.log('Passed')
