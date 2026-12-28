<h1><img src="assets/banner.svg" width="100%" alt="Chart Range Padding"></h1>

Give axes a minimum margin even when measured values have little spread.

![Series → Extents → Padding → Bounds](assets/architecture.svg)

## Use in your project

Copy [chart_range_padding.mjs](chart_range_padding.mjs) into your project. Call paddedDomain with nonempty finite observations and an optional lower or upper axis limit. Set lower to zero for nonnegative metrics and upper to 100 for percentages. Limits must contain the observed values. Very large values can exceed JavaScript numeric range.

## Run the example

Use Node.js 20+ for the example. Run [the example](example.mjs) beside the implementation with `node example.mjs`. It prints `Passed` when the checks succeed.

```javascript
import assert from 'node:assert/strict'
import * as api from './chart_range_padding.mjs'

assert.deepEqual(api.paddedDomain([0, 0], { lower: 0 }), [0, 0.01]);
assert.deepEqual(api.paddedDomain([100], { lower: 0, upper: 100 }), [97, 100]);
assert.deepEqual(api.paddedDomain([-2, 2]), [-2.48, 2.48]);
assert.throws(() => api.paddedDomain([]), RangeError);
console.log('Passed')
```

## Source

Adapted from [Decision-Model-Benchmarks · index.html line 69](https://github.com/4Raisan/Decision-Model-Benchmarks/blob/1e6a2cc2b2a3bcefb9ea7266d245d6ad79da919d/index.html#L69) by Rashen Anupama (4Raisan). Inventory T221 · [MIT license](../../LICENSE).
