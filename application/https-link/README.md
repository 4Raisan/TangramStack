<h1><img src="assets/banner.svg" width="100%" alt="HTTPS Link Validator"></h1>

Require HTTPS and escape the URL before embedding it in generated page markup.

![URL → Protocol → Attribute → HTML](assets/architecture.svg)

## Use in your project

Copy [https_link.mjs](https_link.mjs) into your project. Use the returned string inside a quoted HTML href attribute. It contains escaped markup. Apply a separate hostname policy if the destination must belong to a particular site.

## Run the example

Use Node.js 20+ for the example. Run [the example](example.mjs) beside the implementation with `node example.mjs`. It prints `Passed` when the checks succeed.

```javascript
import assert from 'node:assert/strict'
import * as api from './https_link.mjs'

assert.equal(api.href('https://example.org/?a=1&b=2'), 'https://example.org/?a=1&amp;b=2')
assert.throws(() => api.href('http://example.org'))
assert.throws(() => api.href('https://user@example.org'))
console.log('Passed')
```

## Source

Adapted from Portfolio (private project) by Rashen Anupama (4Raisan). Inventory T208 · [MIT license](../../LICENSE).
