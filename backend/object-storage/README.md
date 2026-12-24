<h1><img src="assets/banner.svg" width="100%" alt="Object Storage Adapter"></h1>

Expose put, get and delete operations behind one object-key interface.

![Object key → Namespace → Storage client → Result](assets/architecture.svg)

## Use in your project

Copy [object_storage.mjs](object_storage.mjs) into your project. Pass an object store implementing the R2 bucket interface. Use a trusted namespace per tenant and enforce authorization in the host. Missing objects and provider errors retain their native semantics.

## Run the example

Use Node.js 20+ for the example. Run [the example](example.mjs) beside the implementation with `node example.mjs`. It prints `Passed` when the checks succeed.

```javascript
import assert from 'node:assert/strict'
import * as api from './object_storage.mjs'

const objects = new Map()
const store = api.storage({ put: objects.set.bind(objects), get: objects.get.bind(objects),
  delete: objects.delete.bind(objects) }, 'team')
store.put('a.txt', 'demo', 'text/plain')
assert.equal(store.get('a.txt'), 'demo')
assert.throws(() => store.get('../private'))
assert.ok(store.remove('a.txt'))
console.log('Passed')
```

## Source

Adapted from [Luxora · backend/src/services/storage.js line 61](https://github.com/4Raisan/Luxora/blob/cc2bc5b560f98ab9c428cd495a58e2bb70310048/backend/src/services/storage.js#L61) by Rashen Anupama (4Raisan). Inventory T013 · [MIT license](../../LICENSE).
