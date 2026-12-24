<h1><img src="assets/banner.svg" width="100%" alt="Account Number Mask"></h1>

Show only a limited portion of an account identifier in responses and receipts.

![Account ID → Normalize → Mask prefix → Receipt](assets/architecture.svg)

## Use in your project

Copy [account_mask.mjs](account_mask.mjs) into your project. Supply a decrypted identifier as a string so leading zeros survive. Short identifiers are fully masked. Decryption belongs to the trusted host.

## Run the example

Use Node.js 20+ for the example. Run [the example](example.mjs) beside the implementation with `node example.mjs`. It prints `Passed` when the checks succeed.

```javascript
import assert from 'node:assert/strict'
import * as api from './account_mask.mjs'

assert.equal(api.mask('0034 5678'), '••••5678')
assert.equal(api.mask('123'), '••••')
assert.equal(api.mask('enc:v1:payload'), '••••')
console.log('Passed')
```

## Source

Adapted from [Luxora · backend/src/services/bankingCrypto.js line 73](https://github.com/4Raisan/Luxora/blob/cc2bc5b560f98ab9c428cd495a58e2bb70310048/backend/src/services/bankingCrypto.js#L73) by Rashen Anupama (4Raisan). Inventory T014 · [MIT license](../../LICENSE).
