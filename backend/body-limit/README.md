<h1><img src="assets/banner.svg" width="100%" alt="Streaming Body Limit"></h1>

Stop reading a request once its byte budget is exceeded, even when the declared size is missing.

![Request → Stream reader → Budget → Byte array](assets/architecture.svg)

## Use in your project

Copy [body_limit.mjs](body_limit.mjs) into your project. Use a Fetch Request and a small positive byte budget. Map errors carrying status 413 to HTTP 413. Set an upstream request timeout and allow memory for both chunks and the assembled result.

## Run the example

Use Node.js 20+ for the example. Run [the example](example.mjs) beside the implementation with `node example.mjs`. It prints `Passed` when the checks succeed.

```javascript
import assert from 'node:assert/strict'
import * as api from './body_limit.mjs'

const post = () => new Request('https://example.org', { method: 'POST', body: 'abc' })
assert.equal((await api.limitedBody(post(), 3)).length, 3)
await assert.rejects(api.limitedBody(post(), 2), { status: 413 })
console.log('Passed')
```

## Source

Adapted from [RaisanWall · src/lib/validation.ts line 25](https://github.com/4Raisan/RaisanWall/blob/d292d607f38148bc135f85bbfc92c941b4e9e57b/src/lib/validation.ts#L25) by Rashen Anupama (4Raisan). Inventory T050 · [MIT license](../../LICENSE).
