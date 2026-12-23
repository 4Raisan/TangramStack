<h1><img src="assets/banner.svg" width="100%" alt="Client Route Matcher"></h1>

Compare client paths with parameterized server routes.

![Route template → Split segments → Match params → Possible link](assets/architecture.svg)

## Use in your project

Copy [route_matcher.mjs](route_matcher.mjs) into your project. Pass pathnames, including optional query strings. Supports colon parameters and bracket segments. Check HTTP methods and base paths separately. Use for source exploration only.

## Run the example

Use Node.js 20+ for the example. Run [the example](example.mjs) beside the implementation with `node example.mjs`. It prints `Passed` when the checks succeed.

```javascript
import assert from 'node:assert/strict'
import * as api from './route_matcher.mjs'

assert.ok(api.matches('/users/:id', '/users/42/?tab=all'))
assert.ok(api.matches('/posts/[slug]', '/posts/news'))
assert.ok(!api.matches('/users/:id', '/users/42/photo'))
assert.ok(!api.matches('/users/1', '/users/2'))
console.log('Passed')
```

## Source

Adapted from [CodeWeb · app/codebase-parser.js line 366](https://github.com/4Raisan/CodeWeb/blob/7c740b837f4bf176f8862b48576072c0d080e9e3/app/codebase-parser.js#L366) by Rashen Anupama (4Raisan). Inventory T176 · [MIT license](../../LICENSE).
