<h1><img src="assets/banner.svg" width="100%" alt="API Base Resolver"></h1>

Resolve the backend address once for all frontend callers.

![Environment → Parse address → Clean path → Base URL](assets/architecture.svg)

## Use in your project

Copy [api_base.mjs](api_base.mjs) into your project. Pass a trusted deployment setting. An empty setting uses the current site’s /api route. Pass the result to a client that appends relative endpoint names.

## Run the example

Use Node.js 20+ for the example. Run [the example](example.mjs) beside the implementation with `node example.mjs`. It prints `Passed` when the checks succeed.

```javascript
import assert from 'node:assert/strict'
import * as api from './api_base.mjs'

assert.equal(api.apiBase(''), '/api')
assert.equal(api.apiBase('https://example.org/v1/'), 'https://example.org/v1/api')
assert.equal(api.apiBase('https://example.org/api/'), 'https://example.org/api')
console.log('Passed')
```

## Source

Adapted from [Luxora · frontend/src/services/api.js line 4](https://github.com/4Raisan/Luxora/blob/cc2bc5b560f98ab9c428cd495a58e2bb70310048/frontend/src/services/api.js#L4) by Rashen Anupama (4Raisan). Inventory T023 · [MIT license](../../LICENSE).
