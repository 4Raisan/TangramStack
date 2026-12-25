<h1><img src="assets/banner.svg" width="100%" alt="Status Pill"></h1>

Draw a compact colored dot and label that update with application state.

![App state → Label → Indicator → Live region](assets/architecture.svg)

## Use in your project

Copy [status_pill.mjs](status_pill.mjs) into your project. Mount in an empty span. Pass colors from your theme and include the meaning in the text for people who cannot distinguish the colors. Avoid rapid live announcements.

## Run the example

Use Node.js 20+ for the example. Run [the example](example.mjs) beside the implementation with `node example.mjs`. It prints `Passed` when the checks succeed.

```javascript
import assert from 'node:assert/strict'
import * as api from './status_pill.mjs'

const root = {
  style: {}, setAttribute(key, value) { this[key] = value },
  ownerDocument: { createElement: () => ({ style: {}, setAttribute() {} }) },
  replaceChildren(...items) { this.items = items }
}
const update = api.statusPill(root)
update('Idle')
update('Connected', 'green')
assert.equal(root.role, 'status')
assert.equal(root.items[1].textContent, 'Connected')
assert.equal(root.items[0].style.backgroundColor, 'green')
console.log('Passed')
```

## Source

Adapted from [Hannah · src/ModernControls.cs line 963](https://github.com/4Raisan/Hannah/blob/edbaa2c940b13f3eca2863ae5a16450b10a2c7f7/src/ModernControls.cs#L963) by Rashen Anupama (4Raisan). Inventory T072 · [MIT license](../../LICENSE).
