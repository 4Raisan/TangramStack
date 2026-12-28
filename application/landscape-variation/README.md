<h1><img src="assets/banner.svg" width="100%" alt="Repeatable Landscape Variation"></h1>

Seed a small visual randomizer so a procedurally drawn scene stays consistent across redraws.

![Scene seed → Generator → Sample → Redraw](assets/architecture.svg)

## Use in your project

Copy [landscape_variation.mjs](landscape_variation.mjs) into your project. Create a fresh sampler with the same integer seed for each redraw. Keep sample order stable for consistent results. Intended for decorative placement only.

## Run the example

Use Node.js 20+ for the example. Run [the example](example.mjs) beside the implementation with `node example.mjs`. It prints `Passed` when the checks succeed.

```javascript
import assert from 'node:assert/strict'
import * as api from './landscape_variation.mjs'

function trees(seed) {
  const sample = api.variation(seed)
  return Array.from({ length: 12 }, () => ({ x: sample() * 800, height: 40 + 60 * sample() }))
}
assert.deepEqual(trees(7), trees(7))
assert.notDeepEqual(trees(7), trees(8))
assert.throws(() => api.variation(-1))
console.log('Passed')
```

## Source

Adapted from Portfolio (private project) by Rashen Anupama (4Raisan). Inventory T211 · [MIT license](../../LICENSE).
