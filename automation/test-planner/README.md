<h1><img src="assets/banner.svg" width="100%" alt="Changed-File Test Planner"></h1>

Classify changed paths into CI suites and expand coverage for structural changes.

![Git changes → Structural edits → Folder rules → Test plan](assets/architecture.svg)

## Use in your project

Copy [test_planner.mjs](test_planner.mjs) into your project. Pass repository-relative paths from git diff --name-status with a folder-to-suite map. Treat null as a request for the full suite. Explicitly review documentation exclusions for documentation-driven builds.

## Run the example

Use Node.js 20+ for the example. Run [the example](example.mjs) beside the implementation with `node example.mjs`. It prints `Passed` when the checks succeed.

```javascript
import assert from 'node:assert/strict'
import * as api from './test_planner.mjs'

const rules = { src: 'unit', 'src/api': 'integration' }
const file = { status: 'M', path: 'src/api/data.js' }
assert.deepEqual(api.plan([file], rules), ['integration', 'unit'])
assert.equal(api.plan([{ ...file, status: 'R100' }], rules), null)
assert.deepEqual(api.plan([{ status: 'M', path: 'README.md' }], rules), [])
console.log('Passed')
```

## Source

Adapted from [Luxora · scripts/ci/plan-checks.mjs line 43](https://github.com/4Raisan/Luxora/blob/cc2bc5b560f98ab9c428cd495a58e2bb70310048/scripts/ci/plan-checks.mjs#L43) by Rashen Anupama (4Raisan). Inventory T022 · [MIT license](../../LICENSE).
