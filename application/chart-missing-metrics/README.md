<h1><img src="assets/banner.svg" width="100%" alt="Missing Chart Metrics"></h1>

Skip observations without both requested values and show an explicit empty chart state.

![Rows → Select → Validate → Render](assets/architecture.svg)

## Use in your project

Copy [chart_missing_metrics.mjs](chart_missing_metrics.mjs) into your project. Pass metric field names for both axes. Explicitly parse stored numeric strings before calling. Use emptyMessage as renderer text when every observation is missing a usable measurement. Zero is a valid measurement.

## Run the example

Use Node.js 20+ for the example. Run [the example](example.mjs) beside the implementation with `node example.mjs`. It prints `Passed` when the checks succeed.

```javascript
import assert from 'node:assert/strict'
import * as api from './chart_missing_metrics.mjs'

const complete = { cost: 0, score: 14 };
const incomplete = [{ score: 9 }, { cost: 1, score: null }, { cost: Infinity, score: 4 }];
assert.deepEqual(api.chartPoints([...incomplete, complete], 'cost', 'score'), {
  points: [{ row: complete, x: 0, y: 14 }], emptyMessage: null,
});
assert.match(api.chartPoints(incomplete, 'cost', 'score').emptyMessage, /No results/);
console.log('Passed')
```

## Source

Adapted from [Decision-Model-Benchmarks · index.html line 61](https://github.com/4Raisan/Decision-Model-Benchmarks/blob/1e6a2cc2b2a3bcefb9ea7266d245d6ad79da919d/index.html#L61) by Rashen Anupama (4Raisan). Inventory T220 · [MIT license](../../LICENSE).
