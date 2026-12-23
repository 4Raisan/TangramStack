<h1><img src="assets/banner.svg" width="100%" alt="Authenticated Create Endpoint"></h1>

Verify the session, parse and validate the submitted JSON, call the storage function and return the created object with 201.

![POST request → Verify session → Validate JSON → Store and return](assets/architecture.svg)

## Use in your project

Copy [create_endpoint.mjs](create_endpoint.mjs) into your project. Use with Fetch-compatible servers. Return null for a rejected session or invalid body. Enforce body limits, authorization, CSRF policy and uniqueness in the host. Let server error middleware handle storage failures.

## Run the example

Use Node.js 20+ for the example. Run [the example](example.mjs) beside the implementation with `node example.mjs`. It prints `Passed` when the checks succeed.

```javascript
import assert from 'node:assert/strict'
import * as api from './create_endpoint.mjs'

const post = api.createEndpoint(() => 7, body => body?.name, (owner, name) => ({ owner, name }))
const request = body => new Request('https://example.org', { method: 'POST', body })
assert.equal((await post(request(JSON.stringify({ name: 'sample' })))).status, 201)
assert.equal((await post(request('{'))).status, 400)
console.log('Passed')
```

## Source

Adapted from [RaisanWall · src/pages/api/posts/index.ts line 20](https://github.com/4Raisan/RaisanWall/blob/d292d607f38148bc135f85bbfc92c941b4e9e57b/src/pages/api/posts/index.ts#L20) by Rashen Anupama (4Raisan). Inventory T240 · [MIT license](../../LICENSE).
