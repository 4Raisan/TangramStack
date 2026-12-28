<h1><img src="assets/banner.svg" width="100%" alt="Public and Private Cache Policy"></h1>

Allow brief public caching for listings while forcing private editor responses to use no-store.

![Response → Visibility → Status → Header](assets/architecture.svg)

## Use in your project

Copy [response_cache_policy.mjs](response_cache_policy.mjs) into your project. Call after authorization and set the returned Cache-Control value on the response. Set shared to true only for identical public responses across all users. User-specific data and responses setting cookies must stay private.

## Run the example

Use Node.js 20+ for the example. Run [the example](example.mjs) beside the implementation with `node example.mjs`. It prints `Passed` when the checks succeed.

```javascript
import assert from 'node:assert/strict'
import * as api from './response_cache_policy.mjs'

assert.equal(api.cachePolicy(), 'private, no-store')
assert.equal(api.cachePolicy({ shared: true }), 'public, max-age=60')
assert.equal(api.cachePolicy({ shared: true, status: 403 }), 'private, no-store')
assert.equal(api.cachePolicy({ shared: true, method: 'POST' }), 'private, no-store')
console.log('Passed')
```

## Source

Adapted from [RaisanWall · src/pages/api/posts/index.ts line 14](https://github.com/4Raisan/RaisanWall/blob/d292d607f38148bc135f85bbfc92c941b4e9e57b/src/pages/api/posts/index.ts#L14) by Rashen Anupama (4Raisan). Inventory T241 · [MIT license](../../LICENSE).
