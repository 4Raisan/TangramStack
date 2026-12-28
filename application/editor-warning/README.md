<h1><img src="assets/banner.svg" width="100%" alt="Unsaved Editor Warning"></h1>

Ask before discarding a dirty form and guard browser navigation while the editor is open.

![Editor → Dirty flag → Close request → Cleanup](assets/architecture.svg)

## Use in your project

Copy [editor_warning.mjs](editor_warning.mjs) into your project. Use one guard per form. Call setDirty(true) on edits and clear it after a successful save. Pass a synchronous confirmation function for in-app navigation. Browser unload prompts depend on user interaction and browser support.

## Run the example

Use Node.js 20+ for the example. Run [the example](example.mjs) beside the implementation with `node example.mjs`. It prints `Passed` when the checks succeed.

```javascript
import assert from 'node:assert/strict'
import * as api from './editor_warning.mjs'

const host = new EventTarget()
let accepted = false
const editor = api.guard(host, () => accepted)
editor.setDirty(true)
assert.equal(editor.close(() => assert.fail()), false)
accepted = true
let closed = false
assert.equal(editor.close(() => { closed = true }), true)
assert.ok(closed)
editor.dispose()
console.log('Passed')
```

## Source

Adapted from [RaisanWall · src/scripts/studio.ts line 102](https://github.com/4Raisan/RaisanWall/blob/d292d607f38148bc135f85bbfc92c941b4e9e57b/src/scripts/studio.ts#L102) by Rashen Anupama (4Raisan). Inventory T238 · [MIT license](../../LICENSE).
