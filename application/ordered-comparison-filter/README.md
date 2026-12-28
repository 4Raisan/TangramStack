<h1><img src="assets/banner.svg" width="100%" alt="Ordered Comparison Filter"></h1>

Resolve selected rows in a stable user-defined order across multiple result sets.

![Groups → Selections → Order → Return](assets/architecture.svg)

## Use in your project

Copy [ordered_comparison_filter.mjs](ordered_comparison_filter.mjs) into your project. Pass an array of result groups, a sequence of keys, a collection of visible keys and a function that gets a row key. Missing rows are skipped independently per group. The first duplicate row and the first occurrence of each ordered key win.

## Run the example

Use Node.js 20+ for the example. Run [the example](example.mjs) beside the implementation with `node example.mjs`. It prints `Passed` when the checks succeed.

```javascript
import assert from 'node:assert/strict'
import * as api from './ordered_comparison_filter.mjs'

const one = { name: 'a', value: 1 };
const two = { name: 'b', value: 2 };
const groups = [[one, two, { name: 'b', value: 3 }], [one, { name: 'c' }], []];
assert.deepEqual(api.compareRows(groups, ['b', 'c', 'a', 'b'], ['a', 'b'], row => row.name),
  [[two, one], [one], []]);
console.log('Passed')
```

## Source

Adapted from [Decision-Model-Benchmarks · index.html line 57](https://github.com/4Raisan/Decision-Model-Benchmarks/blob/1e6a2cc2b2a3bcefb9ea7266d245d6ad79da919d/index.html#L57) by Rashen Anupama (4Raisan). Inventory T219 · [MIT license](../../LICENSE).
