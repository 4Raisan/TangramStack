import assert from 'node:assert/strict'
import * as api from './canvas_density.mjs'

const canvas = { clientWidth: 300, clientHeight: 150 }
assert.equal(api.resize(canvas, 3).scaleX, 2)
assert.equal(canvas.width, 600)
assert.equal(api.resize(canvas, 3).resized, false)
canvas.clientHeight = 0
assert.equal(api.resize(canvas, 2), null)
console.log('Passed')
