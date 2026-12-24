<h1><img src="assets/banner.svg" width="100%" alt="Targeted Event Delivery"></h1>

Dispatch an update to one user, a role or all connected clients.

![Client list → Audience → Send event → Failures](assets/architecture.svg)

## Use in your project

Copy [event_delivery.mjs](event_delivery.mjs) into your project. Pass authenticated clients with current roles and a send callback. Use a trusted audience selected on the server. A slow client can delay completion, so bound writes in the adapter.

## Run the example

Use Node.js 20+ for the example. Run [the example](example.mjs) beside the implementation with `node example.mjs`. It prints `Passed` when the checks succeed.

```javascript
import assert from 'node:assert/strict'
import * as api from './event_delivery.mjs'

const received = []
const clients = [1, 2].map(userId => ({ userId, send: () => received.push(userId) }))
await api.deliver(clients, { kind: 'user', value: 2 }, 'refresh', {})
assert.deepEqual(received, [2])
await assert.rejects(api.deliver(clients, {}, 'refresh', {}))
console.log('Passed')
```

## Source

Adapted from [Luxora · backend/src/services/realtime.js line 130](https://github.com/4Raisan/Luxora/blob/cc2bc5b560f98ab9c428cd495a58e2bb70310048/backend/src/services/realtime.js#L130) by Rashen Anupama (4Raisan). Inventory T030 · [MIT license](../../LICENSE).
