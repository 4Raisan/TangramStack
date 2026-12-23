<h1><img src="assets/banner.svg" width="100%" alt="Upload Type Check"></h1>

Match file signatures against a permitted type and the declared MIME type.

![File header → Magic bytes → Declared MIME → Safe extension](assets/architecture.svg)

## Use in your project

Copy [upload_type.mjs](upload_type.mjs) into your project. Pass the first eight bytes or more as a Uint8Array. Use a server-generated basename. A matching prefix alone cannot establish that a file is safe or decodable.

## Run the example

Use Node.js 20+ for the example. Run [the example](example.mjs) beside the implementation with `node example.mjs`. It prints `Passed` when the checks succeed.

```javascript
import assert from 'node:assert/strict'
import * as api from './upload_type.mjs'

const bytes = new TextEncoder().encode('%PDF-1.7')
assert.equal(api.extension(bytes, 'application/pdf', ['application/pdf']), '.pdf')
assert.equal(api.extension(bytes, 'image/png', ['image/png']), null)
console.log('Passed')
```

## Source

Adapted from [Luxora · backend/src/routes/uploads.js line 38](https://github.com/4Raisan/Luxora/blob/cc2bc5b560f98ab9c428cd495a58e2bb70310048/backend/src/routes/uploads.js#L38) by Rashen Anupama (4Raisan). Inventory T012 · [MIT license](../../LICENSE).
