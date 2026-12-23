<h1><img src="assets/banner.svg" width="100%" alt="Latest Request Wins"></h1>

Ignore stale responses using a unique ticket for each new request.

![New request → Issue ticket → Check on return → Update view](assets/architecture.svg)

## Use in your project

Copy [latest_request.mjs](latest_request.mjs) into your project. Create a gate for each independent view. Check the ticket before applying successes and errors. Invalidate on disposal. Older network calls still run.

## Run the example

Use Node.js 20+ for the example. Run [the example](example.mjs) beside the implementation with `node example.mjs`. It prints `Passed` when the checks succeed.

```javascript
import assert from 'node:assert/strict'
import * as api from './latest_request.mjs'

const gate = api.requestGate()
const first = gate.begin()
const last = gate.begin()
assert.equal(first(), false)
assert.equal(last(), true)
gate.invalidate()
assert.equal(last(), false)
console.log('Passed')
```

## Source

Adapted from [YakKeeper · src/lib/hub-sync.ts line 2](https://github.com/4Raisan/YakKeeper/blob/50ea8b10362fb04a5246a28b185ae5d3eb791352/src/lib/hub-sync.ts#L2) by Rashen Anupama (4Raisan). Inventory T105 · [MIT license](../../LICENSE).
