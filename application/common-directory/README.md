<h1><img src="assets/banner.svg" width="100%" alt="Common Directory Detector"></h1>

Find the shared parent directory of normalized source paths.

![Source paths → Segments → Prefix → Directory](assets/architecture.svg)

## Use in your project

Copy [common_directory.mjs](common_directory.mjs) into your project. Pass normalized repository-relative file paths to `commonDirectory`. It accepts slash and backslash separators and returns a prefix with a trailing slash, or an empty string with fewer than two paths or distinct roots. Path comparison is case-sensitive and lexical. Clean dot segments before calling and apply a separate filesystem containment policy before opening files.

## Run the example

Use Node.js 20+ for the example. Run [the example](example.mjs) beside the implementation with `node example.mjs`. It prints `Passed` when the checks succeed.

```javascript
import assert from 'node:assert/strict'
import * as api from './common_directory.mjs'

const files = ['project/src/index.js', 'project\\tests\\index.test.js']
assert.equal(api.commonDirectory(files), 'project/')
assert.equal(api.commonDirectory(['app/a.js', 'application/b.js']), '')
assert.equal(api.commonDirectory(['app/a.js', 'app/a.js']), 'app/')
assert.equal(api.commonDirectory(['app/a.js']), '')
assert.throws(() => api.commonDirectory(['../a.js', 'app/b.js']), RangeError)
console.log('Passed')
```

## Source

Adapted from [CodeWeb · app/codebase-parser.js line 72](https://github.com/4Raisan/CodeWeb/blob/7c740b837f4bf176f8862b48576072c0d080e9e3/app/codebase-parser.js#L72) by Rashen Anupama (4Raisan). Inventory T263 · [MIT license](../../LICENSE).
