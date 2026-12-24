<h1><img src="assets/banner.svg" width="100%" alt="Scheduled Worker Handler"></h1>

Route a Cloudflare scheduled event to a maintenance function while leaving web requests with Astro.

![Worker entry → HTTP request → Cron event → Runtime](assets/architecture.svg)

## Use in your project

Copy [scheduled_worker.mjs](scheduled_worker.mjs) into your project. Export the returned object as your Worker entry point. Configure triggers.crons in Wrangler. Use an idempotent maintenance function for retries. HTTP calls keep their request, environment and execution context.

## Run the example

Use Node.js 20+ for the example. Run [the example](example.mjs) beside the implementation with `node example.mjs`. It prints `Passed` when the checks succeed.

```javascript
import assert from 'node:assert/strict'
import * as api from './scheduled_worker.mjs'

let runs = 0
const app = api.worker({ fetch: () => new Response('ready') }, () => { runs++ })
assert.equal(await app.fetch().text(), 'ready')
assert.equal(runs, 0)
await app.scheduled({ cron: '0 * * * *' }, {})
assert.equal(runs, 1)
console.log('Passed')
```

## Source

Adapted from [RaisanWall · src/worker.ts line 7](https://github.com/4Raisan/RaisanWall/blob/d292d607f38148bc135f85bbfc92c941b4e9e57b/src/worker.ts#L7) by Rashen Anupama (4Raisan). Inventory T041 · [MIT license](../../LICENSE).
