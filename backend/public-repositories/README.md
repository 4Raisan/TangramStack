<h1><img src="assets/banner.svg" width="100%" alt="Public GitHub Repository Fetcher"></h1>

Request a page of public repositories owned by a GitHub user.

![Account → GitHub → Visibility → Results](assets/architecture.svg)

## Use in your project

Copy [public_repositories.mjs](public_repositories.mjs) into your project. Inject a client for the GitHub REST API that accepts a relative route and returns decoded JSON. It should handle rate limits and errors. This helper reads one page at a time and includes public forks owned by that account.

## Run the example

Use Node.js 20+ for the example. Run [the example](example.mjs) beside the implementation with `node example.mjs`. It prints `Passed` when the checks succeed.

```javascript
import assert from 'node:assert/strict'
import * as api from './public_repositories.mjs'

const repo = { name: 'example', private: false, owner: { login: 'Demo' } }
const items = await api.repositories(path => {
  assert.match(path, /page=2&per_page=30/)
  return [repo, { ...repo, private: true }, { ...repo, owner: { login: 'other' } }]
}, 'demo', 2)
assert.deepEqual(items, [repo])
console.log('Passed')
```

## Source

Adapted from [YakKeeper · src/lib/hub-github.ts line 43](https://github.com/4Raisan/YakKeeper/blob/50ea8b10362fb04a5246a28b185ae5d3eb791352/src/lib/hub-github.ts#L43) by Rashen Anupama (4Raisan). Inventory T260 · [MIT license](../../LICENSE).
