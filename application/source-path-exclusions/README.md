<h1><img src="assets/banner.svg" width="100%" alt="Source Path Exclusions"></h1>

Remove ignored folders and files before parsing a project tree.

![Source tree → Normalize → Filter → Parser](assets/architecture.svg)

## Use in your project

Copy [source_path_exclusions.mjs](source_path_exclusions.mjs) into your project. Filter project-relative paths before reading text. Directory exclusions compare full segments without case sensitivity. The defaults skip dependency trees, common build artifacts, shell environment files and generated maps. Apply host-specific exclusions separately. Treat secret handling and filesystem containment as independent checks.

## Run the example

Use Node.js 20+ for the example. Run [the example](example.mjs) beside the implementation with `node example.mjs`. It prints `Passed` when the checks succeed.

```javascript
import assert from 'node:assert/strict'
import * as api from './source_path_exclusions.mjs'

const ignored = api.sourcePathFilter(['scratch'])
assert.equal(ignored('app\\Node_Modules\\dep.js'), true)
assert.equal(ignored('app/.env.local'), true)
assert.equal(ignored('app/theme.css.map'), true)
assert.equal(ignored('scratch/file.js'), true)
assert.equal(ignored('app/node_modules-utils.js'), false)
assert.equal(ignored('../app/main.js'), true)
console.log('Passed')
```

## Source

Adapted from [CodeWeb · app/codebase-parser.js line 84](https://github.com/4Raisan/CodeWeb/blob/7c740b837f4bf176f8862b48576072c0d080e9e3/app/codebase-parser.js#L84) by Rashen Anupama (4Raisan). Inventory T170 · [MIT license](../../LICENSE).
