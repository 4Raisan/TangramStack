<h1><img src="assets/banner.svg" width="100%" alt="Structured Data Encoder"></h1>

Serialize page metadata into JSON-LD for embedding in a document.

![Page metadata → Context → Serialize → JSON-LD](assets/architecture.svg)

## Use in your project

Copy [structured_data.mjs](structured_data.mjs) into your project. Place the returned text inside a script element of type application/ld+json. Supply trusted plain JSON data and validate required schema fields separately. Use a raw text context only.

## Run the example

Use Node.js 20+ for the example. Run [the example](example.mjs) beside the implementation with `node example.mjs`. It prints `Passed` when the checks succeed.

```javascript
import assert from 'node:assert/strict'
import * as api from './structured_data.mjs'

const fields = { '@type': 'Article', headline: 'A </script> example' }
const encoded = api.jsonLd(fields)
assert.ok(!encoded.includes('<'))
assert.equal(JSON.parse(encoded).headline, fields.headline)
console.log('Passed')
```

## Source

Adapted from [RaisanWall · src/lib/seo.ts line 13](https://github.com/4Raisan/RaisanWall/blob/d292d607f38148bc135f85bbfc92c941b4e9e57b/src/lib/seo.ts#L13) by Rashen Anupama (4Raisan). Inventory T054 · [MIT license](../../LICENSE).
