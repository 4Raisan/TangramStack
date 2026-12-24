import assert from 'node:assert/strict'
import * as api from './event_stream.mjs'

let source, count = 0
class TestStream extends EventTarget {
  constructor() { super(); source = this }
  close() { this.closed = true }
}
const stop = api.subscribe('/events', { task: () => count++ }, () => count++, TestStream)
for (const name of ['open', 'task', 'open']) source.dispatchEvent(new Event(name))
stop()
source.dispatchEvent(new Event('task'))
assert.equal(count, 2)
assert.ok(source.closed)
console.log('Passed')
