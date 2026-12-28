<h1><img src="assets/banner.svg" width="100%" alt="Renamed Filter Migration"></h1>

Translate old model labels when loading saved chart settings so prior selections remain usable.

![Settings → Aliases → Catalog → Restore](assets/architecture.svg)

## Use in your project

Copy [filter_name_migration.mjs](filter_name_migration.mjs) into your project. Parse saved JSON before calling migrateFilters. Pass an ordered list of current names and a Map of old names to current names. Missing visibility defaults to all names. An intentionally empty visibility list stays empty. Resolve chained aliases in your Map before calling.

## Run the example

Use Node.js 20+ for the example. Run [the example](example.mjs) beside the implementation with `node example.mjs`. It prints `Passed` when the checks succeed.

```javascript
import assert from 'node:assert/strict'
import * as api from './filter_name_migration.mjs'

const names = ['A2', 'B'];
const aliases = new Map([['A1', 'A2']]);
const saved = { order: ['B', 'A1', 'obsolete', 'A2'], visible: ['A1', 'A2'], theme: 'dark' };
assert.deepEqual(api.migrateFilters(saved, names, aliases), {
  order: ['B', 'A2'], visible: ['A2'], theme: 'dark',
});
assert.deepEqual(api.migrateFilters({ visible: [] }, names).visible, []);
assert.deepEqual(api.migrateFilters(null, names).visible, names);
console.log('Passed')
```

## Source

Adapted from [Decision-Model-Benchmarks · index.html line 36](https://github.com/4Raisan/Decision-Model-Benchmarks/blob/1e6a2cc2b2a3bcefb9ea7266d245d6ad79da919d/index.html#L36) by Rashen Anupama (4Raisan). Inventory T218 · [MIT license](../../LICENSE).
