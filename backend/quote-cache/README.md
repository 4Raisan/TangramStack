<h1><img src="assets/banner.svg" width="100%" alt="Currency Quote Cache"></h1>

Reuse a recent exchange rate for conversions.

![Currency pair → TTL check → Provider → Quote](assets/architecture.svg)

## Use in your project

Copy [quote_cache.mjs](quote_cache.mjs) into your project. Create a cache per pair. Supply a rate loader with a timeout and specify a TTL in milliseconds. Expired quotes fail closed on provider errors. The timestamp records local retrieval time.

## Run the example

Use Node.js 20+ for the example. Run [the example](example.mjs) beside the implementation with `node example.mjs`. It prints `Passed` when the checks succeed.

```javascript
import assert from 'node:assert/strict'
import * as api from './quote_cache.mjs'

let time = 0, calls = 0
const get = api.quotes(() => ++calls, 100, () => time)
assert.equal((await get()).rate, 1)
assert.equal((await get()).rate, 1)
time = 100
assert.equal((await get()).rate, 2)
console.log('Passed')
```

## Source

Adapted from [Luxora · backend/src/services/currency.js line 10](https://github.com/4Raisan/Luxora/blob/cc2bc5b560f98ab9c428cd495a58e2bb70310048/backend/src/services/currency.js#L10) by Rashen Anupama (4Raisan). Inventory T036 · [MIT license](../../LICENSE).
