<h1><img src="assets/banner.svg" width="100%" alt="Pending Migration Runner"></h1>

Apply committed migrations with the project’s installed Prisma CLI.

![Project root → Local Prisma CLI → Migrate deploy → Exit status](assets/architecture.svg)

## Use in your project

Copy [prisma_deploy.mjs](prisma_deploy.mjs) into your project. Install Prisma locally and commit migrations. Run deploy() from the project root with the database connection supplied through the environment. Use the returned process status in CI. The offline example injects a runner.

## Run the example

Use Node.js 20+ for the example. Run [the example](example.mjs) beside the implementation with `node example.mjs`. It prints `Passed` when the checks succeed.

```javascript
import assert from 'node:assert/strict'
import * as api from './prisma_deploy.mjs'

const run = (exe, args) => {
  assert.deepEqual(args.slice(1), ['migrate', 'deploy'])
  return { status: 0 }
}
assert.equal(api.deploy('.', run, 'cli.js'), 0)
assert.throws(() => api.deploy('.', () => ({ status: 1 }), 'cli.js'), /failed/)
console.log('Passed')
```

## Source

Adapted from [Luxora · backend/prisma/run-migrations.js line 29](https://github.com/4Raisan/Luxora/blob/cc2bc5b560f98ab9c428cd495a58e2bb70310048/backend/prisma/run-migrations.js#L29) by Rashen Anupama (4Raisan). Inventory T017 · [MIT license](../../LICENSE).
