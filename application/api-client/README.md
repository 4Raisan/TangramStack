<h1><img src="assets/banner.svg" width="100%" alt="JSON and Form Client"></h1>

Attach bearer credentials and caller headers, serialize JSON and let the browser set multipart boundaries.

![Relative path → Origin check → Encode body → Fetch response](assets/architecture.svg)

## Use in your project

Copy [api_client.mjs](api_client.mjs) into your project. Use a trusted HTTPS base and pass a path on that origin. Read the returned Response with the appropriate decoder. Redirects are rejected to keep credentials on the intended origin.

## Run the example

Use Node.js 20+ for the example. Run [the example](example.mjs) beside the implementation with `node example.mjs`. It prints `Passed` when the checks succeed.

```javascript
import assert from 'node:assert/strict'
import * as api from './api_client.mjs'

const request = api.client('https://example.org/', (url, init) => init)
assert.equal((await request('items', { data: [1] })).body, '[1]')
assert.equal((await request('items', { data: new FormData() })).headers.has('Content-Type'), false)
await assert.rejects(request('//other.example/'), /origin/)
console.log('Passed')
```

## Source

Adapted from [Luxora · frontend/src/services/api.js line 17](https://github.com/4Raisan/Luxora/blob/cc2bc5b560f98ab9c428cd495a58e2bb70310048/frontend/src/services/api.js#L17) by Rashen Anupama (4Raisan). Inventory T024 · [MIT license](../../LICENSE).
