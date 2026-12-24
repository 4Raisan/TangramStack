<h1><img src="assets/banner.svg" width="100%" alt="One-Use Email Confirmation"></h1>

Claim an unused, unexpired verification record inside a transaction before changing the account.

![Link token → Transaction → Account → Commit](assets/architecture.svg)

## Use in your project

Copy [email_confirmation.mjs](email_confirmation.mjs) into your project. Provide a transaction callback. Its claim method must atomically mark one unused record with expiry greater than now and return its account and email. Throwing must roll back both writes. Store times in epoch milliseconds.

## Run the example

Use Node.js 20+ for the example. Run [the example](example.mjs) beside the implementation with `node example.mjs`. It prints `Passed` when the checks succeed.

```javascript
import assert from 'node:assert/strict'
import * as api from './email_confirmation.mjs'

const records = new Map()
import { createHash } from 'node:crypto'
records.set(createHash('sha256').update('demo').digest('hex'), { userId: 3, email: 'a@example.org' })
const run = work => work({
  claim: key => { const row = records.get(key); records.delete(key); return row },
  confirmEmail: id => id === 3
})
assert.equal(await api.confirm('demo', run), true)
assert.equal(await api.confirm('demo', run), false)
console.log('Passed')
```

## Source

Adapted from [Luxora · backend/src/routes/auth.js line 167](https://github.com/4Raisan/Luxora/blob/cc2bc5b560f98ab9c428cd495a58e2bb70310048/backend/src/routes/auth.js#L167) by Rashen Anupama (4Raisan). Inventory T003 · [MIT license](../../LICENSE).
