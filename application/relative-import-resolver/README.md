<h1><img src="assets/banner.svg" width="100%" alt="Relative Import Resolver"></h1>

Try candidate extensions and local paths to connect an import to a tracked file.

![Import → Context → Candidates → Index](assets/architecture.svg)

## Use in your project

Copy [relative_import_resolver.mjs](relative_import_resolver.mjs) into your project. Pass a Set of normalized, project-relative paths separated with forward slashes. The nearest tracked package.json anchors slash paths and default aliases. Optionally pass a project-relative sourceRoot for aliases. This lookup uses a fixed JavaScript and TypeScript extension order and skips package exports, custom bundler mappings, and bare dependencies.

## Run the example

Use Node.js 20+ for the example. Run [the example](example.mjs) beside the implementation with `node example.mjs`. It prints `Passed` when the checks succeed.

```javascript
import assert from 'node:assert/strict'
import * as api from './relative_import_resolver.mjs'

const files = new Set(['apps/web/package.json', 'apps/web/src/util.ts', 'apps/web/src/list/index.jsx', 'outside.ts'])
const from = 'apps/web/src/view.ts'
assert.equal(api.resolveRelativeImport(from, './util.js?raw', files), 'apps/web/src/util.ts')
assert.equal(api.resolveRelativeImport(from, '/src/list', files), 'apps/web/src/list/index.jsx')
assert.equal(api.resolveRelativeImport(from, '@/util', files), 'apps/web/src/util.ts')
assert.equal(api.resolveRelativeImport(from, '../../../../outside', files), null)
assert.equal(api.resolveRelativeImport(from, 'outside', files), null)
console.log('Passed')
```

## Source

Adapted from [CodeWeb · app/codebase-parser.js line 229](https://github.com/4Raisan/CodeWeb/blob/7c740b837f4bf176f8862b48576072c0d080e9e3/app/codebase-parser.js#L229) by Rashen Anupama (4Raisan). Inventory T172 · [MIT license](../../LICENSE).
