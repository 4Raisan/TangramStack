import assert from 'node:assert/strict'
import * as api from './popup_shade.mjs'

const layer = { style: {}, setAttribute() {} }
const show = api.popupShade(layer)
const closeOld = show()
const closeCurrent = show()
closeOld()
assert.equal(layer.hidden, false)
closeCurrent()
assert.equal(layer.hidden, true)
console.log('Passed')
