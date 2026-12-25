<h1><img src="assets/banner.svg" width="100%" alt="Slot Conflict Translator"></h1>

Convert a PostgreSQL exclusion violation wrapped by Prisma into a slot-taken result.

![Write error → SQLSTATE → Constraint → API](assets/architecture.svg)

## Use in your project

Copy [slot_conflict.mjs](slot_conflict.mjs) into your project. Set the constraint name to your PostgreSQL exclusion constraint. Call inside a catch block. Only structured driver or Prisma metadata is recognized. Unknown failures propagate to your normal error handler.

## Run the example

Use Node.js 20+ for the example. Run [the example](example.mjs) beside the implementation with `node example.mjs`. It prints `Passed` when the checks succeed.

```javascript
import assert from 'node:assert/strict'
import * as api from './slot_conflict.mjs'

const detail = { code: '23P01', constraint: 'bookings_no_overlap' }
assert.equal(api.translate({ meta: detail }).status, 409)
assert.equal(api.translate(detail).code, 'SLOT_TAKEN')
assert.throws(() => api.translate(new Error('database offline')), /offline/)
console.log('Passed')
```

## Source

Adapted from [Sprinkle · src/lib/bookings.ts line 122](https://github.com/4Raisan/Sprinkle/blob/46decd97a0d163bc147eaf8f6d288a10ad9462af/src/lib/bookings.ts#L122) by Rashen Anupama (4Raisan). Inventory T112 · [MIT license](../../LICENSE).
