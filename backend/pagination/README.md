<h1><img src="assets/banner.svg" width="100%" alt="Bounded Page Parser"></h1>

Convert incoming page parameters into a limited database query and return pagination metadata.

![Query strings → Validate → Limit offset → Page metadata](assets/architecture.svg)

## Use in your project

Copy [pagination.mjs](pagination.mjs) into your project. Pass query values as strings or numbers and the total matching record count. Apply the returned offset and limit with a stable sort. Large offsets can still be expensive.

## Run the example

Use Node.js 20+ for the example. Run [the example](example.mjs) beside the implementation with `node example.mjs`. It prints `Passed` when the checks succeed.

```javascript
import assert from 'node:assert/strict'
import * as api from './pagination.mjs'

const result = api.page({ page: '2', limit: '900' }, 101)
assert.equal(result.offset, 100)
assert.equal(result.pages, 2)
assert.throws(() => api.page({ page: '-1' }, 10))
console.log('Passed')
```

## Source

Adapted from [Luxora · backend/src/middleware/pagination.js line 14](https://github.com/4Raisan/Luxora/blob/cc2bc5b560f98ab9c428cd495a58e2bb70310048/backend/src/middleware/pagination.js#L14) by Rashen Anupama (4Raisan). Inventory T028 · [MIT license](../../LICENSE).
