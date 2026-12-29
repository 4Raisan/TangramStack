<h1><img src="assets/banner.svg" width="100%" alt="Package Dependency Extractor"></h1>

Read package dependencies and retain the manifest group for each entry.

![Manifest text → Sections → Entries → Declarations](assets/architecture.svg)

## Use in your project

Copy [package_dependencies.mjs](package_dependencies.mjs) into your project. Read a package.json manifest as text and pass it to `packageDependencies`. Display or group the returned declarations by name, version and manifest section. A package listed in multiple sections retains one entry per section. An invalid manifest or a manifest without declarations returns an empty array. Values are declaration strings and may be workspace references or URLs. This reader performs no lockfile or version resolution.

## Run the example

Use Node.js 20+ for the example. Run [the example](example.mjs) beside the implementation with `node example.mjs`. It prints `Passed` when the checks succeed.

```javascript
import assert from 'node:assert/strict'
import * as api from './package_dependencies.mjs'

const manifest = JSON.stringify({
  dependencies: { 'example-ui': '^2.0.0' },
  devDependencies: { 'example-build': 'workspace:*', invalid: true },
  peerDependencies: { 'example-ui': '>=2' },
  optionalDependencies: ['ignored']
})
assert.deepEqual(api.packageDependencies(manifest), [
  { name: 'example-ui', version: '^2.0.0', group: 'dependencies' },
  { name: 'example-build', version: 'workspace:*', group: 'devDependencies' },
  { name: 'example-ui', version: '>=2', group: 'peerDependencies' }
])
assert.deepEqual(api.packageDependencies('null'), [])
assert.deepEqual(api.packageDependencies('{'), [])
console.log('Passed')
```

## Source

Adapted from [CodeWeb · app/codebase-parser.js line 408](https://github.com/4Raisan/CodeWeb/blob/7c740b837f4bf176f8862b48576072c0d080e9e3/app/codebase-parser.js#L408) by Rashen Anupama (4Raisan). Inventory T265 · [MIT license](../../LICENSE).
