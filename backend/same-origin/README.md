<h1><img src="assets/banner.svg" width="100%" alt="Same-Origin Write Check"></h1>

Compare the Origin header with the request URL before accepting a browser write.

![Browser write → Target URL → Compare → Handler](assets/architecture.svg)

## Use in your project

Copy [same_origin.mjs](same_origin.mjs) into your project. Run before browser mutations using a trusted canonical request URL. Reject missing or opaque origins. Keep session authentication and CSRF controls in place. Non-browser clients can supply arbitrary headers.

## Run the example

Use Node.js 20+ for the example. Run [the example](example.mjs) beside the implementation with `node example.mjs`. It prints `Passed` when the checks succeed.

```javascript
import assert from 'node:assert/strict'
import * as api from './same_origin.mjs'

const request = origin => new Request('https://example.org/save', {
  method: 'POST', headers: origin ? { Origin: origin } : {}
})
assert.ok(api.sameOrigin(request('https://example.org')))
assert.ok(!api.sameOrigin(request('https://example.org:444')))
assert.ok(!api.sameOrigin(request()))
console.log('Passed')
```

## Source

Adapted from [RaisanWall · src/lib/auth.ts line 9](https://github.com/4Raisan/RaisanWall/blob/d292d607f38148bc135f85bbfc92c941b4e9e57b/src/lib/auth.ts#L9) by Rashen Anupama (4Raisan). Inventory T046 · [MIT license](../../LICENSE).
