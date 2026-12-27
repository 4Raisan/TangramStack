<h1><img src="assets/banner.svg" width="100%" alt="Python Import Resolver"></h1>

Map Python package and module names to candidate source files.

![Import → Roots → Index → Result](assets/architecture.svg)

## Use in your project

Copy [python_import_resolver.mjs](python_import_resolver.mjs) into your project. Pass the module portion from your import parser and a Set of forward-slash project-relative paths. Absolute imports check configured roots in order. Relative imports use the importing file and stop at its package root. The lookup recognizes regular packages and source modules. Namespace packages, interpreter import hooks and installed libraries require separate handling.

## Run the example

Use Node.js 20+ for the example. Run [the example](example.mjs) beside the implementation with `node example.mjs`. It prints `Passed` when the checks succeed.

```javascript
import assert from 'node:assert/strict'
import * as api from './python_import_resolver.mjs'

const files = new Set(['src/pkg/__init__.py', 'src/pkg/sub/__init__.py', 'src/pkg/db.py', 'lib/fallback.py'])
const from = 'src/pkg/sub/main.py'
assert.equal(api.resolvePythonImport(from, '..db', files), 'src/pkg/db.py')
assert.equal(api.resolvePythonImport(from, '.', files), 'src/pkg/sub/__init__.py')
assert.equal(api.resolvePythonImport(from, 'pkg', files), 'src/pkg/__init__.py')
assert.equal(api.resolvePythonImport(from, 'fallback', files), 'lib/fallback.py')
assert.equal(api.resolvePythonImport(from, '...pkg', files), null)
console.log('Passed')
```

## Source

Adapted from [CodeWeb · app/codebase-parser.js line 244](https://github.com/4Raisan/CodeWeb/blob/7c740b837f4bf176f8862b48576072c0d080e9e3/app/codebase-parser.js#L244) by Rashen Anupama (4Raisan). Inventory T173 · [MIT license](../../LICENSE).
