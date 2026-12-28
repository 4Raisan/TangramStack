<h1><img src="assets/banner.svg" width="100%" alt="Visibility-Aware Animation Loop"></h1>

Start a frame only for a visible scene in an active tab and resume on visibility changes.

![Scene → Tab → Frame → Schedule](assets/architecture.svg)

## Use in your project

Copy [visible_animation.mjs](visible_animation.mjs) into your project. Pass a DOM element and synchronous drawing callback. Call the returned cleanup function on unmount. Requires IntersectionObserver. Use the frame timestamp to handle long pauses and respect reduced motion in your host.

## Run the example

Use Node.js 20+ for the example. Run [the example](example.mjs) beside the implementation with `node example.mjs`. It prints `Passed` when the checks succeed.

```javascript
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
```

## Source

Adapted from Portfolio (private project) by Rashen Anupama (4Raisan). Inventory T209 · [MIT license](../../LICENSE).
