<h1><img src="assets/banner.svg" width="100%" alt="HTTP Route Extractor"></h1>

Identify server route declarations and retain their source location for inspection.

![Source → Patterns → Offsets → Result](assets/architecture.svg)

## Use in your project

Copy [http_route_extractor.mjs](http_route_extractor.mjs) into your project. Pass JavaScript, TypeScript, Python, Java, Kotlin, or Go source with its language name and path. The scanner reports common literal route forms and attributes declarations to their source lines. Comments and strings may yield matches. Handle dynamically composed routes, router prefixes and framework-specific method defaults in the host.

## Run the example

Use Node.js 20+ for the example. Run [the example](example.mjs) beside the implementation with `node example.mjs`. It prints `Passed` when the checks succeed.

```javascript
import assert from 'node:assert/strict'
import * as api from './http_route_extractor.mjs'

const js = '\nrouter.get("/users", list)\nrouter.all("/health", check)'
assert.deepEqual(api.extractRoutes(js, 'JavaScript', 'routes.js'), [
  { method: 'GET', path: '/users', line: 2, filePath: 'routes.js' },
  { method: 'ANY', path: '/health', line: 3, filePath: 'routes.js' },
])
const python = '@api.route("/tasks", methods=["GET", "POST"])\n@api.delete("/tasks/<id>")'
assert.deepEqual(api.extractRoutes(python, 'Python', 'routes.py').map(route => route.method),
  ['GET', 'POST', 'DELETE'])
assert.deepEqual(api.extractRoutes('mux.HandleFunc("/status", check)', 'Go', 'main.go')[0],
  { method: 'ANY', path: '/status', line: 1, filePath: 'main.go' })
console.log('Passed')
```

## Source

Adapted from [CodeWeb · app/codebase-parser.js line 277](https://github.com/4Raisan/CodeWeb/blob/7c740b837f4bf176f8862b48576072c0d080e9e3/app/codebase-parser.js#L277) by Rashen Anupama (4Raisan). Inventory T174 · [MIT license](../../LICENSE).
