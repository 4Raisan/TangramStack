import assert from 'node:assert/strict'
import * as api from './title_drag.mjs'

let count = 0
const label = {
  addEventListener(type, fn) { this.press = fn },
  removeEventListener(type, fn) { if (this.press === fn) delete this.press }
}
const dispose = api.titleDrag(label, () => count++)
const event = { button: 0, isPrimary: true, target: label, preventDefault() {} }
label.press({ ...event, target: {} })
label.press({ ...event, button: 2 })
label.press(event)
assert.equal(count, 1)
dispose()
assert.equal(label.press, undefined)
console.log('Passed')
