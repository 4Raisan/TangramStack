<h1><img src="assets/banner.svg" width="100%" alt="Thumbnail Refresh"></h1>

Refresh source thumbnails in the background and discard results from an older selection generation.

![Selection → Cancel → Thumbnail → Render](assets/architecture.svg)

## Use in your project

Copy [thumbnail_refresh.mjs](thumbnail_refresh.mjs) into your project. Create one loader per picker. Pass the signal to the image fetcher and call cancel on close. Sequential reads bound concurrency within each refresh. Errors for the active selection propagate to the caller.

## Run the example

Use Node.js 20+ for the example. Run [the example](example.mjs) beside the implementation with `node example.mjs`. It prints `Passed` when the checks succeed.

```javascript
import assert from 'node:assert/strict'
import * as api from './thumbnail_refresh.mjs'

let finish
const seen = []
const picker = api.thumbnails(id => id === 1
  ? new Promise(resolve => { finish = resolve }) : 'new', (id, image) => seen.push([id, image]))
const prior = picker.refresh([1, 3])
await picker.refresh([2])
finish('old')
await prior
assert.deepEqual(seen, [[2, 'new']])
console.log('Passed')
```

## Source

Adapted from [Hannah · src/ModernControls.cs line 1141](https://github.com/4Raisan/Hannah/blob/edbaa2c940b13f3eca2863ae5a16450b10a2c7f7/src/ModernControls.cs#L1141) by Rashen Anupama (4Raisan). Inventory T062 · [MIT license](../../LICENSE).
