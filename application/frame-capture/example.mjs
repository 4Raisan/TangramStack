import assert from 'node:assert/strict'
import * as api from './frame_capture.mjs'

const calls = []
const page = {
  evaluate: async (_, t) => calls.push(t ?? 'paint'),
  screenshot: async ({type}) => type
}
for await (const frame of api.capture(page, 2, 4)) assert.equal(frame, 'png')
assert.deepEqual(calls, [0, 'paint', 0.25, 'paint'])
await assert.rejects(api.capture(page, 2, 0).next(), RangeError)
console.log('Passed')
