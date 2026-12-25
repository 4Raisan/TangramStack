<h1><img src="assets/banner.svg" width="100%" alt="Storage Backend Selector"></h1>

Select a storage adapter by configuration and check its required operations at startup.

![Configuration → Registry → Adapter → Application](assets/architecture.svg)

## Use in your project

Copy [storage_selector.mjs](storage_selector.mjs) into your project. Register factories in a Map using trusted configuration. Inject credentials through the factory closure. Unknown providers fail at startup to avoid silently switching to local storage. The adapter owns connection cleanup.

## Run the example

Use Node.js 20+ for the example. Run [the example](example.mjs) beside the implementation with `node example.mjs`. It prints `Passed` when the checks succeed.

```javascript
import assert from 'node:assert/strict'
import * as api from './storage_selector.mjs'

const files = new Map()
const factories = new Map([['memory', () => ({
  get: key => files.get(key),
  put: (key, value) => files.set(key, value),
  remove: key => files.delete(key)
})]])
const store = await api.openStore('memory', factories)
store.put('demo', 2)
assert.equal(store.get('demo'), 2)
await assert.rejects(api.openStore('other', factories), /Unknown/)
console.log('Passed')
```

## Source

Adapted from [Quick-Drop-11 · lib/storage.js line 169](https://github.com/4Raisan/Quick-Drop-11/blob/dda7dff471796a756a850a992a9cf4e12407afbd/lib/storage.js#L169) by Rashen Anupama (4Raisan). Inventory T096 · [MIT license](../../LICENSE).
