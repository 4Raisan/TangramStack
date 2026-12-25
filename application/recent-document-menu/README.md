<h1><img src="assets/banner.svg" width="100%" alt="Recent Document Menu"></h1>

Maintain a stored list of recently opened files with a clear-history action.

![Open event → History → Storage → Menu](assets/architecture.svg)

## Use in your project

Copy [recent_document_menu.mjs](recent_document_menu.mjs) into your project. Create `recentDocuments(localStorage)` once and call `remember({ id, name })` after successfully opening a document. Render the returned names as text and resolve IDs using your own document registry. Use `clear()` for a Clear History action. Include no private paths unless they are part of your intended browser storage policy. Browser storage failures propagate so the app can tell the user. This API assumes one writer per storage key and may lose simultaneous updates across tabs.

## Run the example

Use Node.js 20+ for the example. Run [the example](example.mjs) beside the implementation with `node example.mjs`. It prints `Passed` when the checks succeed.

```javascript
import assert from 'node:assert/strict'
import * as api from './recent_document_menu.mjs'

const values = new Map()
const storage = {
  getItem: key => values.get(key) ?? null,
  setItem: (key, value) => values.set(key, String(value)),
  removeItem: key => values.delete(key),
}
const history = api.recentDocuments(storage, { limit: 2 })
history.remember({ id: 'a', name: 'Report', bytes: [1, 2] })
assert.ok(!('bytes' in JSON.parse(values.get('recent-documents-v1'))[0]))
history.remember({ id: 'b', name: 'Report' })
assert.deepEqual(history.list().map(item => item.id), ['b', 'a'])
history.remember({ id: 'c', name: 'Notes' })
history.remember({ id: 'b', name: 'Updated report' })
assert.deepEqual(history.list().map(({ id, name }) => [id, name]), [['b', 'Updated report'], ['c', 'Notes']])
assert.ok(history.list().every(item => Number.isFinite(item.openedAt) && !('bytes' in item)))
history.clear()
assert.deepEqual(history.list(), [])
storage.setItem('recent-documents-v1', '{bad json')
assert.deepEqual(history.list(), [])
console.log('Passed')
```

## Source

Adapted from [OmniView · app/src/utils/storage.js line 33](https://github.com/4Raisan/OmniView/blob/a0e9ffa1bd5d3e39006c443087af706be75957e4/app/src/utils/storage.js#L33) by Rashen Anupama (4Raisan). Inventory T127 · [MIT license](../../LICENSE).
