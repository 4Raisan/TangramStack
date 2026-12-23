<h1><img src="assets/banner.svg" width="100%" alt="Repository Card Formatter"></h1>

Derive bounded display fields and a fallback description from authoritative GitHub data.

![Repository data → Clean values → Build summary → Card fields](assets/architecture.svg)

## Use in your project

Copy [repository_card.mjs](repository_card.mjs) into your project. Pass a GitHub repository object with name, description and language. Render values as text in your UI. Length caps count Unicode code points. Fetch metadata and handle visibility in the host application.

## Run the example

Use Node.js 20+ for the example. Run [the example](example.mjs) beside the implementation with `node example.mjs`. It prints `Passed` when the checks succeed.

```javascript
import assert from 'node:assert/strict'
import * as api from './repository_card.mjs'

const card = api.repositoryCard({ name: ' Demo ', description: null })
assert.equal(card.title, 'Demo')
assert.equal(card.summary, 'Explore Demo on GitHub.')
const long = api.repositoryCard({ name: 'Demo', description: 'a'.repeat(300) })
assert.equal(long.summary.length, 240)
assert.equal(long.description.length, 300)
assert.throws(() => api.repositoryCard({ name: ' ' }), TypeError)
console.log('Passed')
```

## Source

Adapted from [YakKeeper · src/lib/hub-github.ts line 61](https://github.com/4Raisan/YakKeeper/blob/50ea8b10362fb04a5246a28b185ae5d3eb791352/src/lib/hub-github.ts#L61) by Rashen Anupama (4Raisan). Inventory T102 · [MIT license](../../LICENSE).
