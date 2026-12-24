<h1><img src="assets/banner.svg" width="100%" alt="Dated Sitemap Generator"></h1>

Escape URLs and include optional modification dates for public pages.

![Public paths → Resolve URLs → XML escaping → Sitemap](assets/architecture.svg)

## Use in your project

Copy [sitemap.mjs](sitemap.mjs) into your project. Pass canonical absolute paths and a Map of optional YYYY-MM-DD modification dates. Serve as application/xml. Split very large sites into multiple sitemaps and supply accurate publication dates.

## Run the example

Use Node.js 20+ for the example. Run [the example](example.mjs) beside the implementation with `node example.mjs`. It prints `Passed` when the checks succeed.

```javascript
import assert from 'node:assert/strict'
import * as api from './sitemap.mjs'

const path = '/list?a=1&b=2'
const xml = api.sitemap('https://example.org', [path], new Map([[path, '2026-01-01']]))
assert.ok(xml.includes('a=1&amp;b=2') && xml.includes('<lastmod>2026-01-01</lastmod>'))
assert.throws(() => api.sitemap('https://example.org', ['//other.example/']))
console.log('Passed')
```

## Source

Adapted from [RaisanWall · src/pages/sitemap.xml.ts line 10](https://github.com/4Raisan/RaisanWall/blob/d292d607f38148bc135f85bbfc92c941b4e9e57b/src/pages/sitemap.xml.ts#L10) by Rashen Anupama (4Raisan). Inventory T053 · [MIT license](../../LICENSE).
