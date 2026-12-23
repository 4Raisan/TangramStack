import assert from 'node:assert/strict'
import * as api from './window_controls.mjs'

let active = true
const events = []
const bar = api.controls({ busy: () => active, close: () => events.push('close'),
  minimize: () => events.push('minimize') })
assert.equal(bar.close(), false)
bar.minimize()
active = false
assert.equal(bar.close(), true)
assert.deepEqual(events, ['minimize', 'close'])
console.log('Passed')
