<h1><img src="assets/banner.svg" width="100%" alt="Project Membership Check"></h1>

Admit owners or accepted members and check blocked status before returning board data.

![Identity → Project → Policy → Return](assets/architecture.svg)

## Use in your project

Copy [project_access.mjs](project_access.mjs) into your project. Pass the authenticated user ID from the server. The store must scope membership and blocks by project and user. A block overrides ownership. Return only public fields to the client after this check.

## Run the example

Use Node.js 20+ for the example. Run [the example](example.mjs) beside the implementation with `node example.mjs`. It prints `Passed` when the checks succeed.

```javascript
import assert from 'node:assert/strict'
import * as api from './project_access.mjs'

const store = {
  project: id => ({ id, ownerId: 'owner' }),
  blocked: (_, user) => user === 'blocked',
  membership: (projectId, userId) => ({ projectId, userId, status: 'accepted' })
}
assert.equal(await api.accessible(store, 'p', 'blocked'), null)
assert.equal((await api.accessible(store, 'p', 'member')).id, 'p')
assert.equal(await api.accessible(store, 'p', null), null)
console.log('Passed')
```

## Source

Adapted from [YakKeeper · src/lib/hub-tasks.ts line 8](https://github.com/4Raisan/YakKeeper/blob/50ea8b10362fb04a5246a28b185ae5d3eb791352/src/lib/hub-tasks.ts#L8) by Rashen Anupama (4Raisan). Inventory T106 · [MIT license](../../LICENSE).
