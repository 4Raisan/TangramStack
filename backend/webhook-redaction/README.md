<h1><img src="assets/banner.svg" width="100%" alt="Webhook Log Redactor"></h1>

Walk nested callback data and mask sensitive fields before recording an event.

![Callback JSON → Walk fields → Sensitive keys → Log copy](assets/architecture.svg)

## Use in your project

Copy [webhook_redaction.mjs](webhook_redaction.mjs) into your project. Pass parsed JSON. Extend the field matcher for your provider. Free text and unexpected keys can still contain personal data. Prefer logging only necessary event fields.

## Run the example

Use Node.js 20+ for the example. Run [the example](example.mjs) beside the implementation with `node example.mjs`. It prints `Passed` when the checks succeed.

```javascript
import assert from 'node:assert/strict'
import * as api from './webhook_redaction.mjs'

const event = { items: [{ email: 'a@example.org' }], id: 7 }
const safe = api.redact(event)
assert.equal(safe.items[0].email, '[redacted]')
assert.equal(safe.id, 7)
assert.equal(event.items[0].email, 'a@example.org')
console.log('Passed')
```

## Source

Adapted from [Luxora · backend/src/services/webhookEvents.js line 23](https://github.com/4Raisan/Luxora/blob/cc2bc5b560f98ab9c428cd495a58e2bb70310048/backend/src/services/webhookEvents.js#L23) by Rashen Anupama (4Raisan). Inventory T011 · [MIT license](../../LICENSE).
