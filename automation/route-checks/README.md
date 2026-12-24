<h1><img src="assets/banner.svg" width="100%" alt="Post-Deploy Route Checks"></h1>

Request the homepage, feed, sitemap and robots file with retries and a timeout after deployment.

![Site origin → HTTP probe → Retry failures → Report](assets/architecture.svg)

## Use in your project

Copy [route_checks.mjs](route_checks.mjs) into your project. Use an HTTPS origin and same-origin paths after deployment. Redirects fail the check so a redirect to login cannot hide an outage. Checks cover HTTP status only. The injected fetch function keeps the example offline.

## Run the example

Use Node.js 20+ for the example. Run [the example](example.mjs) beside the implementation with `node example.mjs`. It prints `Passed` when the checks succeed.

```javascript
import assert from 'node:assert/strict'
import * as api from './route_checks.mjs'

let calls = 0
const send = () => new Response(null, { status: ++calls === 1 ? 503 : 200 })
const result = await api.probe('https://example.org', ['/'], { send })
assert.equal(result.get('/'), 200)
assert.equal(calls, 2)
console.log('Passed')
```

## Source

Adapted from [RaisanWall · .github/workflows/wall.yml line 58](https://github.com/4Raisan/RaisanWall/blob/d292d607f38148bc135f85bbfc92c941b4e9e57b/.github/workflows/wall.yml#L58) by Rashen Anupama (4Raisan). Inventory T040 · [MIT license](../../LICENSE).
