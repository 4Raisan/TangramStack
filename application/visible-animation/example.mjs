import assert from 'node:assert/strict'
import * as api from './visible_animation.mjs'

let notify, next, draws = 0
const doc = new EventTarget()
const host = {
  document: doc,
  IntersectionObserver: class {
    constructor(callback) { notify = callback }
    observe() {}
    disconnect() {}
  },
  requestAnimationFrame(fn) { next = fn; return 0 },
  cancelAnimationFrame() { next = null }
}
const stop = api.animate({}, () => draws++, host)
notify([{ isIntersecting: true }])
next(10)
assert.equal(draws, 1)
doc.hidden = true
doc.dispatchEvent(new Event('visibilitychange'))
assert.equal(next, null)
doc.hidden = false
doc.dispatchEvent(new Event('visibilitychange'))
assert.equal(typeof next, 'function')
stop()
assert.equal(next, null)
console.log('Passed')
