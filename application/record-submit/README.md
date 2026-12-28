<h1><img src="assets/banner.svg" width="100%" alt="Create or Edit Submitter"></h1>

Select POST or PATCH and the corresponding resource path from whether an existing record is being edited.

![Editor → Record ID → Request → Result](assets/architecture.svg)

## Use in your project

Copy [record_submit.mjs](record_submit.mjs) into your project. Pass a trusted collection path and a fetch-compatible client that supplies your app’s authentication and request protections. Omit the ID when creating. Clear dirty state only after the returned promise resolves.

## Run the example

Use Node.js 20+ for the example. Run [the example](example.mjs) beside the implementation with `node example.mjs`. It prints `Passed` when the checks succeed.

```javascript
import assert from 'node:assert/strict'
import * as api from './record_submit.mjs'

const calls = []
const request = (path, options) => {
  calls.push([path, options.method])
  return { ok: true }
}
await api.submit(request, '/items/', {})
await api.submit(request, '/items', {}, 0)
assert.deepEqual(calls, [['/items', 'POST'], ['/items/0', 'PATCH']])
await assert.rejects(api.submit(() => ({ ok: false, status: 409 }), '/items', {}))
console.log('Passed')
```

## Source

Adapted from [RaisanWall · src/scripts/studio.ts line 205](https://github.com/4Raisan/RaisanWall/blob/d292d607f38148bc135f85bbfc92c941b4e9e57b/src/scripts/studio.ts#L205) by Rashen Anupama (4Raisan). Inventory T239 · [MIT license](../../LICENSE).
