<h1><img src="assets/banner.svg" width="100%" alt="URL Slug Builder"></h1>

Normalize a title into a path segment for public post links.

![Page title → Normalize → Join words → Path segment](assets/architecture.svg)

## Use in your project

Copy [url_slug.mjs](url_slug.mjs) into your project. Pass a human-readable title. Non-Latin titles may fall back to post. Resolve collisions in your storage layer with a unique ID or suffix.

## Run the example

Use Node.js 20+ for the example. Run [the example](example.mjs) beside the implementation with `node example.mjs`. It prints `Passed` when the checks succeed.

```javascript
import assert from 'node:assert/strict'
import * as api from './url_slug.mjs'

assert.equal(api.slug(' Café & Tea! '), 'cafe-tea')
assert.equal(api.slug('a long title', 2), 'a')
assert.equal(api.slug('...'), 'post')
console.log('Passed')
```

## Source

Adapted from [RaisanWall · src/lib/validation.ts line 101](https://github.com/4Raisan/RaisanWall/blob/d292d607f38148bc135f85bbfc92c941b4e9e57b/src/lib/validation.ts#L101) by Rashen Anupama (4Raisan). Inventory T051 · [MIT license](../../LICENSE).
