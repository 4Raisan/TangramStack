<h1><img src="assets/banner.svg" width="100%" alt="GitHub Ownership Check"></h1>

Fetch fresh repository metadata by ID and check public visibility and ownership against the connected GitHub identity.

![Connected user → GitHub API → Public owner ID → Repository](assets/architecture.svg)

## Use in your project

Copy [github_ownership.mjs](github_ownership.mjs) into your project. Use the connected identity from a verified session. Pass GitHub numeric IDs as decimal strings. This checks personal ownership. Organization permissions require a separate policy.

## Run the example

Use Node.js 20+ for the example. Run [the example](example.mjs) beside the implementation with `node example.mjs`. It prints `Passed` when the checks succeed.

```javascript
import assert from 'node:assert/strict'
import * as api from './github_ownership.mjs'

const send = () => Response.json({ id: 42, private: false, owner: { id: 8 } })
assert.equal((await api.ownedRepo('42', '8', send)).id, 42)
await assert.rejects(api.ownedRepo('42', '9', send), /Ownership/)
console.log('Passed')
```

## Source

Adapted from [YakKeeper · src/lib/hub-github.ts line 50](https://github.com/4Raisan/YakKeeper/blob/50ea8b10362fb04a5246a28b185ae5d3eb791352/src/lib/hub-github.ts#L50) by Rashen Anupama (4Raisan). Inventory T101 · [MIT license](../../LICENSE).
