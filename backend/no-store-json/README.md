<h1><img src="assets/banner.svg" width="100%" alt="Non-Cacheable JSON Response"></h1>

Set content type, no-store and nosniff consistently when writing an API response.

![Handler → JSON → Headers → HTTP](assets/architecture.svg)

## Use in your project

Copy [no_store_json.mjs](no_store_json.mjs) into your project. Use with a Node HTTP response before writing any headers. Supply a status that permits a body. Serialization errors leave the response untouched for your error handler.

## Run the example

Use Node.js 20+ for the example. Run [the example](example.mjs) beside the implementation with `node example.mjs`. It prints `Passed` when the checks succeed.

```javascript
import assert from 'node:assert/strict'
import * as api from './no_store_json.mjs'

const res = {
  writeHead(code, headers) { this.code = code; this.headers = headers },
  end(body) { this.body = body }
}
assert.throws(() => api.sendJson(res, 200, undefined))
assert.equal(res.code, undefined)
api.sendJson(res, 201, { ok: true })
assert.equal(res.headers['Cache-Control'], 'no-store')
assert.deepEqual(JSON.parse(res.body), { ok: true })
console.log('Passed')
```

## Source

Adapted from [Quick-Drop-11 · lib/http.js line 15](https://github.com/4Raisan/Quick-Drop-11/blob/dda7dff471796a756a850a992a9cf4e12407afbd/lib/http.js#L15) by Rashen Anupama (4Raisan). Inventory T100 · [MIT license](../../LICENSE).
