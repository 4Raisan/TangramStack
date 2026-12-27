import assert from 'node:assert/strict'
import * as api from './parser_worker_cancellation.mjs'

const workers = []
const runner = api.createParserRunner({
  makeWorker() {
    const handlers = {}
    const worker = {
      addEventListener(type, callback) { handlers[type] = callback },
      postMessage(payload) { this.payload = payload },
      terminate() { this.terminated = true },
      handlers,
    }
    workers.push(worker)
    return worker
  },
  fallback: value => value + '-local',
})
const first = runner.run('earlier')
const second = runner.run('current')
assert.deepEqual(await first, { cancelled: true })
assert.equal(workers[0].terminated, true)
workers[0].handlers.message({ data: { type: 'result', document: 'stale' } })
workers[1].handlers.message({ data: { type: 'result', document: 'new' } })
assert.deepEqual(await second, { document: 'new' })
const third = runner.run('third')
workers[2].handlers.error()
assert.deepEqual(await third, { document: 'third-local' })
const fourth = runner.run('fourth')
runner.cancel()
assert.deepEqual(await fourth, { cancelled: true })
const timeout = api.createParserRunner({
  makeWorker: () => ({ addEventListener() {}, postMessage() {}, terminate() {} }),
  fallback: value => value,
  timeout: 1,
})
assert.match((await timeout.run('value')).error.message, /timed out/)
console.log('Passed')
