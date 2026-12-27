<h1><img src="assets/banner.svg" width="100%" alt="Frontend Call Finder"></h1>

Extract frontend API call sites and the paths they request from source text.

![Source → Calls → Options → Result](assets/architecture.svg)

## Use in your project

Copy [frontend_call_finder.mjs](frontend_call_finder.mjs) into your project. Pass JavaScript or TypeScript text. The scanner recognizes fetch, apiRequest and axios with root-relative literal paths. Query strings and fragments are removed. Use an AST when false matches in comments or nested options matter, and handle computed paths, clients and methods separately.

## Run the example

Use Node.js 20+ for the example. Run [the example](example.mjs) beside the implementation with `node example.mjs`. It prints `Passed` when the checks succeed.

```javascript
import assert from 'node:assert/strict'
import * as api from './frontend_call_finder.mjs'

const lines = [
  'fetch("/api/tasks?limit=10")',
  'fetch("/api/" + suffix)',
  'fetch("/api/tasks", { method: "POST", body: JSON.stringify(data) })',
  'axios.delete("/api/tasks/3#details")',
  'fetch("//other.example/tasks")',
  'fetch("/api/tasks", { method: verb })',
]
assert.deepEqual(api.findFrontendCalls(lines.join('\n')).map(({ path, method, line }) => [path, method, line]), [
  ['/api/tasks', 'GET', 1],
  ['/api/tasks', 'POST', 3],
  ['/api/tasks/3', 'DELETE', 4],
  ['/api/tasks', 'ANY', 6],
])
console.log('Passed')
```

## Source

Adapted from [CodeWeb · app/codebase-parser.js line 330](https://github.com/4Raisan/CodeWeb/blob/7c740b837f4bf176f8862b48576072c0d080e9e3/app/codebase-parser.js#L330) by Rashen Anupama (4Raisan). Inventory T175 · [MIT license](../../LICENSE).
