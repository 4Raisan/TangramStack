<h1><img src="assets/banner.svg" width="100%" alt="Parser Worker Cancellation"></h1>

Cancel an earlier parser worker when a new document is selected and handle fallback parsing.

![Selection → Worker → Fallback → Consumer](assets/architecture.svg)

## Use in your project

Copy [parser_worker_cancellation.mjs](parser_worker_cancellation.mjs) into your project. Supply a factory that creates a fresh browser Worker and a synchronous fallback parser. The worker accepts the payload and replies once with type result and document, or type error and message. Check cancelled before applying results. Worker timeouts return errors. A synchronous fallback can block the UI for large input.

## Run the example

Use Node.js 20+ for the example. Run [the example](example.mjs) beside the implementation with `node example.mjs`. It prints `Passed` when the checks succeed.

```javascript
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
```

## Source

Adapted from [CodeWeb · app/app.js line 1012](https://github.com/4Raisan/CodeWeb/blob/7c740b837f4bf176f8862b48576072c0d080e9e3/app/app.js#L1012) by Rashen Anupama (4Raisan). Inventory T178 · [MIT license](../../LICENSE).
