<h1><img src="assets/banner.svg" width="100%" alt="Direct Migration Connection"></h1>

Use an explicit direct URL or derive one from the Neon pooler hostname for migration locks.

![Database URL → Direct override → Neon hostname → Migration URL](assets/architecture.svg)

## Use in your project

Copy [direct_connection.mjs](direct_connection.mjs) into your project. Pass DATABASE_URL and an optional DIRECT_URL. Only Neon hostnames with the expected suffix are rewritten. Other providers should supply their own direct URL. Treat the result as secret.

## Run the example

Use Node.js 20+ for the example. Run [the example](example.mjs) beside the implementation with `node example.mjs`. It prints `Passed` when the checks succeed.

```javascript
import assert from 'node:assert/strict'
import * as api from './direct_connection.mjs'

const pooled = 'postgresql://db-pooler.region.neon.tech/app?sslmode=require'
assert.equal(api.directUrl(pooled), 'postgresql://db.region.neon.tech/app?sslmode=require')
assert.equal(api.directUrl(pooled, 'postgres://localhost/app'), 'postgres://localhost/app')
console.log('Passed')
```

## Source

Adapted from [Luxora · backend/prisma/run-migrations.js line 18](https://github.com/4Raisan/Luxora/blob/cc2bc5b560f98ab9c428cd495a58e2bb70310048/backend/prisma/run-migrations.js#L18) by Rashen Anupama (4Raisan). Inventory T016 · [MIT license](../../LICENSE).
