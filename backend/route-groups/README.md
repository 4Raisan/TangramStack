<h1><img src="assets/banner.svg" width="100%" alt="Route Group Switch"></h1>

Mount selected Express routers by service ownership so one app can serve a subset of endpoints.

![Service config → Resolve routes → Load routers → Mount paths](assets/architecture.svg)

## Use in your project

Copy [route_groups.mjs](route_groups.mjs) into your project. Supply a trusted registry with mount paths and loader functions. Await startup before listening. Keep authorization middleware in each service. Restart the process after a mount failure.

## Run the example

Use Node.js 20+ for the example. Run [the example](example.mjs) beside the implementation with `node example.mjs`. It prints `Passed` when the checks succeed.

```javascript
import assert from 'node:assert/strict'
import * as api from './route_groups.mjs'

const routes = []
const app = { use: (path, router) => routes.push(path) }
const groups = { users: { path: '/users', load: () => () => {} } }
await api.mount(app, groups, ['users', 'users'])
assert.deepEqual(routes, ['/users'])
await assert.rejects(api.mount(app, groups, ['missing']))
console.log('Passed')
```

## Source

Adapted from [Luxora · backend/src/app.js line 87](https://github.com/4Raisan/Luxora/blob/cc2bc5b560f98ab9c428cd495a58e2bb70310048/backend/src/app.js#L87) by Rashen Anupama (4Raisan). Inventory T027 · [MIT license](../../LICENSE).
