import assert from 'node:assert/strict'
import * as api from './copy_feedback.mjs'

let state, next
const timers = {
  setTimeout(fn) { next = fn; return fn },
  clearTimeout(fn) { if (fn === next) next = undefined }
}
const button = api.copyFeedback(async text => {
  if (!text) throw new Error('Empty')
}, value => { state = value }, 500, timers)
await button.copy('a')
const first = next
await button.copy('b')
first()
assert.equal(state, 'copied')
next()
assert.equal(state, 'copy')
await assert.rejects(button.copy(''), /Empty/)
assert.equal(state, 'copy')
button.dispose()
assert.equal(next, undefined)
console.log('Passed')
