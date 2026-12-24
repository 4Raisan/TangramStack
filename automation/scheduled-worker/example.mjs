import assert from 'node:assert/strict'
import * as api from './scheduled_worker.mjs'

let runs = 0
const app = api.worker({ fetch: () => new Response('ready') }, () => { runs++ })
assert.equal(await app.fetch().text(), 'ready')
assert.equal(runs, 0)
await app.scheduled({ cron: '0 * * * *' }, {})
assert.equal(runs, 1)
console.log('Passed')
